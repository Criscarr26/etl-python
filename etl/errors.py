class InvalidTransactionError(Exception):
    """Excepción personalizada para errores en las transacciones."""
    def __init__(self, message="Transacción inválida detectada."):
        super().__init__(message)
