import uuid

from ... import TransactionKind
from ...interface import GatewayConfig, GatewayResponse, PaymentData

GATEWAY_NAME = "Cash on Delivery"


def get_client_token(**_):
    return str(uuid.uuid4())


def authorize(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    return GatewayResponse(
        is_success=True,
        action_required=False,
        transaction_id=f"COD-{payment_information.payment_id}",
        kind=TransactionKind.AUTH,
        amount=payment_information.amount,
        currency=payment_information.currency,
        error=None,
        raw_response={"message": "Cash on delivery authorized for physical collection."}
    )


def process_payment(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    # For COD, we usually just authorize.
    # Capture happens manually later when the driver returns with cash.
    return authorize(payment_information, config)


def capture(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    return GatewayResponse(
        is_success=True,
        action_required=False,
        transaction_id=payment_information.token or f"COD-{payment_information.payment_id}",
        kind=TransactionKind.CAPTURE,
        amount=payment_information.amount,
        currency=payment_information.currency,
        error=None
    )


def void(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    return GatewayResponse(
        is_success=True,
        action_required=False,
        transaction_id=payment_information.token or f"COD-{payment_information.payment_id}",
        kind=TransactionKind.VOID,
        amount=payment_information.amount,
        currency=payment_information.currency,
        error=None
    )


def refund(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    return GatewayResponse(
        is_success=True,
        action_required=False,
        transaction_id=payment_information.token or f"COD-{payment_information.payment_id}",
        kind=TransactionKind.REFUND,
        amount=payment_information.amount,
        currency=payment_information.currency,
        error=None
    )


def confirm(payment_information: PaymentData, config: GatewayConfig) -> GatewayResponse:
    """Perform confirm transaction."""
    return GatewayResponse(
        is_success=True,
        action_required=False,
        transaction_id=payment_information.token or f"COD-{payment_information.payment_id}",
        kind=TransactionKind.CAPTURE,
        amount=payment_information.amount,
        currency=payment_information.currency,
        error=None,
    )
