

from decimal import Decimal

from database.connection import get_connection


def get_performance_summary(account_id=None):
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total_trades,
                SUM(CASE WHEN net_pnl > 0 THEN 1 ELSE 0 END) AS winning_trades,
                SUM(CASE WHEN net_pnl < 0 THEN 1 ELSE 0 END) AS losing_trades,
                COALESCE(SUM(net_pnl), 0) AS net_profit,
                COALESCE(
                    SUM(CASE WHEN net_pnl > 0 THEN net_pnl ELSE 0 END),
                    0
                ) AS gross_profit,
                COALESCE(
                    SUM(CASE WHEN net_pnl < 0 THEN ABS(net_pnl) ELSE 0 END),
                    0
                ) AS gross_loss
            FROM trades
            WHERE status = 'CLOSED'

        """
        values = ()

        if account_id is not None:

            query += " AND account_id = %s"
            values = (account_id,)

        cursor.execute(query, values)

        result = cursor.fetchone()

        total = result["total_trades"] or 0
        wins = result["winning_trades"] or 0
        losses = result["losing_trades"] or 0

        gross_profit = Decimal(str(result["gross_profit"]))
        gross_loss = Decimal(str(result["gross_loss"]))

        win_rate = (
            Decimal(wins) / Decimal(total) * 100
            if total else Decimal("0")
        )

        profit_factor = (
            gross_profit / gross_loss
            if gross_loss > 0
            else None
        )

        return {
            "total_trades": total,
            "winning_trades": wins,
            "losing_trades": losses,
            "win_rate": win_rate,
            "gross_profit": gross_profit,
            "gross_loss": gross_loss,
            "net_profit": Decimal(str(result["net_profit"])),
            "profit_factor": profit_factor
        }

    finally:
        cursor.close()
        connection.close()