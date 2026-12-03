import os
import psycopg

def mark_paid(reference, amount_kobo):
    """Mark a transaction as paid in the database."""
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        cur = conn.execute(
            """UPDATE transactions
            SET transaction_status = 'paid', paid_at = now()
            WHERE reference = %s
                AND amount_kobo =%s
                AND transaction_status = 'pending'
            """,
            (reference,amount_kobo),
        )
        return cur.rowcount == 1