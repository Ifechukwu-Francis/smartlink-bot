import os
import psycopg


def mark_paid(reference, amount_kobo):
    """Mark a transaction as paid in the database."""
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        cur = conn.execute(
            """
            UPDATE transactions
            SET transaction_status = 'paid', paid_at = now()
            WHERE reference = %s
              AND amount_kobo = %s
              AND transaction_status = 'pending'
            """,
            (reference, amount_kobo),
        )
        return cur.rowcount == 1


def claim_voucher(reference):
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        # 1. The paid payment that has no voucher yet
        payment = conn.execute(
            """
            SELECT id, plan_id, client_id, telegram_id
            FROM transactions
            WHERE reference = %s
              AND transaction_status = 'paid'
              AND voucher_id IS NULL
            FOR UPDATE
            """,
            (reference,),
        ).fetchone()
        if payment is None:
            return None
        payment_id, plan_id, client_id, telegram_id = payment

        # 2. One voucher nobody else is holding
        voucher = conn.execute(
            """
            SELECT id, username, password
            FROM vouchers
            WHERE plan_id = %s AND client_id = %s
              AND voucher_status = 'available'
            ORDER BY id
            LIMIT 1
            FOR UPDATE SKIP LOCKED
            """,
            (plan_id, client_id),
        ).fetchone()
        if voucher is None:
            return None
        voucher_id, username, password = voucher

        # 3. Mark it sold and attach it to the payment
        conn.execute(
            """
            UPDATE vouchers
            SET voucher_status = 'sold', sold_to_telegram_id = %s, sold_at = now()
            WHERE id = %s
            """,
            (telegram_id, voucher_id),
        )
        conn.execute(
            "UPDATE transactions SET voucher_id = %s WHERE id = %s",
            (voucher_id, payment_id),
        )
        return username, password, telegram_id