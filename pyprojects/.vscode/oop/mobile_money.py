"""Mobile Money Simulator (OOP capstone).

Amounts are in UGX. Build order follows the hints:
exceptions -> Wallet -> Transaction -> FeePolicy -> Notifier -> Service.
"""

import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, asdict
from datetime import datetime


# ---------------------------------------------------------------------------
# STEP 1: Custom exceptions (one shared parent, three specific children)
# ---------------------------------------------------------------------------
class MobileMoneyError(Exception):
    """Parent of all mobile money errors."""


class InsufficientFundsError(MobileMoneyError):
    """Raised when a wallet does not have enough money."""


class InvalidAmountError(MobileMoneyError):
    """Raised when an amount is zero, negative or not a number."""


class UnknownWalletError(MobileMoneyError):
    """Raised when a phone number is not registered."""


def _check_amount(amount):
    """Shared validation: amount must be a positive number."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
        raise InvalidAmountError(f"Amount must be a positive number, got {amount!r}")


# ---------------------------------------------------------------------------
# STEP 2: Transaction (frozen dataclass, so a record can never be altered)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Transaction:
    sender: str
    receiver: str
    amount: float
    fee: float
    timestamp: datetime

    def to_dict(self):
        data = asdict(self)
        data["timestamp"] = self.timestamp.isoformat()  # JSON cannot store datetime
        return data

    @classmethod
    def from_dict(cls, data):
        data = dict(data)
        data["timestamp"] = datetime.fromisoformat(data["timestamp"])
        return cls(**data)


# ---------------------------------------------------------------------------
# STEP 3: Wallet (private balance, read-only property, own history)
# ---------------------------------------------------------------------------
class Wallet:
    def __init__(self, owner, phone, network="MTN", balance=0):
        self.owner = owner
        self.phone = phone
        self.network = network
        self._balance = 0          # underscore = private by convention
        self._history = []         # this wallet's transactions
        if balance:
            self.deposit(balance)

    @property
    def balance(self):
        """Read-only: there is no setter, so wallet.balance = 5 fails."""
        return self._balance

    @property
    def history(self):
        return tuple(self._history)  # a copy, so outsiders cannot edit it

    def deposit(self, amount):
        _check_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        _check_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError(
                f"{self.owner} has {self._balance}, tried to withdraw {amount}"
            )
        self._balance -= amount

    def record(self, transaction):
        self._history.append(transaction)

    def to_dict(self):
        return {
            "owner": self.owner,
            "phone": self.phone,
            "network": self.network,
            "balance": self._balance,
            "history": [t.to_dict() for t in self._history],
        }

    @classmethod
    def from_dict(cls, data):
        wallet = cls(data["owner"], data["phone"], data["network"])
        wallet._balance = data["balance"]
        wallet._history = [Transaction.from_dict(t) for t in data["history"]]
        return wallet

    def __repr__(self):
        return f"Wallet({self.owner}, {self.phone}, {self.network}, balance={self._balance})"


# ---------------------------------------------------------------------------
# STEP 4: Fee policies (abstract base class + interchangeable subclasses)
# ---------------------------------------------------------------------------
class FeePolicy(ABC):
    @abstractmethod
    def calculate_fee(self, sender, receiver, amount):
        """Return the fee for sending `amount` from sender to receiver."""


class TieredFee(FeePolicy):
    """Small fee for small amounts, bigger fee for bigger amounts."""

    TIERS = [(5_000, 100), (50_000, 500), (float("inf"), 1_500)]

    def calculate_fee(self, sender, receiver, amount):
        for limit, fee in self.TIERS:
            if amount <= limit:
                return fee


class SameNetworkFreeFee(FeePolicy):
    """Free inside one network; otherwise fall back to another policy."""

    def __init__(self, fallback=None):
        self.fallback = fallback or TieredFee()

    def calculate_fee(self, sender, receiver, amount):
        if sender.network == receiver.network:
            return 0
        return self.fallback.calculate_fee(sender, receiver, amount)


# ---------------------------------------------------------------------------
# STEP 5: Notifier (observer, stretch goal)
# ---------------------------------------------------------------------------
class Notifier:
    """Prints messages. Swap or extend it later for SMS/email."""

    def __init__(self):
        self.messages = []

    def notify(self, wallet, message):
        self.messages.append((wallet.phone, message))
        print(f"[SMS to {wallet.phone}] {message}")


# ---------------------------------------------------------------------------
# STEP 6: The service that ties everything together
# ---------------------------------------------------------------------------
class MobileMoneyService:
    def __init__(self, fee_policy, notifier=None):
        self._fee_policy = fee_policy      # injected, so fees are swappable
        self._notifier = notifier
        self._wallets = {}                 # phone -> Wallet

    def register(self, wallet):
        self._wallets[wallet.phone] = wallet
        return wallet

    def get_wallet(self, phone):
        try:
            return self._wallets[phone]
        except KeyError:
            raise UnknownWalletError(f"No wallet registered for {phone}") from None

    def transfer(self, sender_phone, receiver_phone, amount):
        # --- Phase 1: CHECK everything. Nothing is changed in this phase. ---
        _check_amount(amount)
        sender = self.get_wallet(sender_phone)
        receiver = self.get_wallet(receiver_phone)
        if sender is receiver:
            raise MobileMoneyError("Cannot send money to yourself")
        fee = self._fee_policy.calculate_fee(sender, receiver, amount)
        if sender.balance < amount + fee:
            raise InsufficientFundsError(
                f"Need {amount + fee} (amount {amount} + fee {fee}), "
                f"but balance is {sender.balance}"
            )

        # --- Phase 2: APPLY. Every check passed, so these cannot fail. ---
        sender.withdraw(amount + fee)
        receiver.deposit(amount)
        tx = Transaction(sender_phone, receiver_phone, amount, fee, datetime.now())
        sender.record(tx)
        receiver.record(tx)

        if self._notifier:
            self._notifier.notify(sender, f"Sent {amount} to {receiver.owner}. Fee {fee}.")
            self._notifier.notify(receiver, f"Received {amount} from {sender.owner}.")
        return tx

    # --- Save / load everything as JSON ---
    def save(self, path):
        data = {"wallets": [w.to_dict() for w in self._wallets.values()]}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @classmethod
    def load(cls, path, fee_policy, notifier=None):
        service = cls(fee_policy, notifier)
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for wallet_data in data["wallets"]:
            service.register(Wallet.from_dict(wallet_data))
        return service


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    service = MobileMoneyService(SameNetworkFreeFee(), Notifier())
    service.register(Wallet("Kenneth", "0771000001", "MTN", 100_000))
    service.register(Wallet("Namayanja", "0771000002", "MTN", 5_000))
    service.register(Wallet("Sarah", "0701000003", "Airtel", 0))

    service.transfer("0771000001", "0771000002", 20_000)   # same network: free
    service.transfer("0771000001", "0701000003", 30_000)   # cross network: tiered fee

    try:
        service.transfer("0771000002", "0701000003", 1_000_000)
    except MobileMoneyError as error:
        print("Failed safely:", error)

    for phone in ("0771000001", "0771000002", "0701000003"):
        print(service.get_wallet(phone))
