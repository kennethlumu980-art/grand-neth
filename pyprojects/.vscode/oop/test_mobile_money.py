import dataclasses

import pytest

from mobile_money import (
    InsufficientFundsError, InvalidAmountError, MobileMoneyError,
    MobileMoneyService, Notifier, SameNetworkFreeFee, TieredFee,
    Transaction, UnknownWalletError, Wallet,
)


@pytest.fixture
def service():
    s = MobileMoneyService(SameNetworkFreeFee(), Notifier())
    s.register(Wallet("Ann", "111", "MTN", 100_000))
    s.register(Wallet("Ben", "222", "MTN", 0))
    s.register(Wallet("Cy", "333", "Airtel", 0))
    return s


# ---- Unhappy paths first ----
def test_transfer_with_too_little_money(service):
    with pytest.raises(InsufficientFundsError):
        service.transfer("111", "222", 1_000_000)


def test_negative_amount_rejected(service):
    with pytest.raises(InvalidAmountError):
        service.transfer("111", "222", -50)


def test_unknown_receiver(service):
    with pytest.raises(UnknownWalletError):
        service.transfer("111", "999", 1_000)


def test_failed_transfer_changes_nothing(service):
    with pytest.raises(MobileMoneyError):
        service.transfer("111", "222", 1_000_000)
    assert service.get_wallet("111").balance == 100_000
    assert service.get_wallet("222").balance == 0
    assert service.get_wallet("111").history == ()


def test_all_errors_share_one_parent(service):
    with pytest.raises(MobileMoneyError):
        service.transfer("111", "999", 1_000)


# ---- Happy paths ----
def test_same_network_transfer_is_free(service):
    tx = service.transfer("111", "222", 20_000)
    assert tx.fee == 0
    assert service.get_wallet("111").balance == 80_000
    assert service.get_wallet("222").balance == 20_000


def test_cross_network_transfer_charges_tiered_fee(service):
    tx = service.transfer("111", "333", 30_000)
    assert tx.fee == 500
    assert service.get_wallet("111").balance == 100_000 - 30_000 - 500
    assert service.get_wallet("333").balance == 30_000


def test_fee_must_be_covered_too(service):
    # Exactly the balance, but the fee pushes it over.
    with pytest.raises(InsufficientFundsError):
        service.transfer("111", "333", 100_000)


def test_balance_is_read_only():
    w = Wallet("Ann", "111")
    with pytest.raises(AttributeError):
        w.balance = 1_000_000


def test_transaction_is_frozen(service):
    tx = service.transfer("111", "222", 1_000)
    with pytest.raises(dataclasses.FrozenInstanceError):
        tx.amount = 1


def test_history_recorded_for_both_wallets(service):
    service.transfer("111", "222", 1_000)
    assert len(service.get_wallet("111").history) == 1
    assert len(service.get_wallet("222").history) == 1


def test_tiered_fee_tiers():
    fee = TieredFee()
    assert fee.calculate_fee(None, None, 1_000) == 100
    assert fee.calculate_fee(None, None, 20_000) == 500
    assert fee.calculate_fee(None, None, 500_000) == 1_500


def test_notifier_called_after_transfer(service):
    service.transfer("111", "222", 1_000)
    assert len(service._notifier.messages) == 2


def test_save_and_load_roundtrip(service, tmp_path):
    service.transfer("111", "333", 30_000)
    path = tmp_path / "bank.json"
    service.save(path)

    loaded = MobileMoneyService.load(path, SameNetworkFreeFee())
    assert loaded.get_wallet("111").balance == service.get_wallet("111").balance
    assert loaded.get_wallet("333").balance == 30_000
    assert isinstance(loaded.get_wallet("111").history[0], Transaction)
