"""Entorno de Alembic. Usa la conexión que abre `migrar.py`; no se ejecuta solo."""

from alembic import context

context.configure(
    connection=context.config.attributes["conexion"],
    target_metadata=None,
    transaction_per_migration=True,
)
with context.begin_transaction():
    context.run_migrations()
