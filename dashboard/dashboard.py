
import tkinter as tk
from tkinter import ttk, messagebox

from modules.analytics import get_performance_summary
from modules.trades import get_trades

from reports.excel_export import export_trades_to_excel
from reports.pdf_export import export_trades_to_pdf


class TradingDashboard:

    def __init__(self, root):
        self.root = root

        self.root.title("Forex & Crypto Trade Journal")
        self.root.geometry("1100x650")
        self.root.configure(bg="#202020")

        self.create_widgets()
        self.refresh_data()

    def create_widgets(self):
        # Dashboard title
        title = tk.Label(
            self.root,
            text="FOREX & CRYPTO TRADE JOURNAL",
            font=("Arial", 20, "bold"),
            bg="#202020",
            fg="white"
        )
        title.pack(pady=15)

        # Performance summary
        summary_frame = tk.Frame(
            self.root,
            bg="#202020"
        )
        summary_frame.pack(fill="x", padx=15)

        self.summary_label = tk.Label(
            summary_frame,
            text="Loading statistics...",
            font=("Arial", 12),
            bg="#202020",
            fg="white",
            justify="left"
        )
        self.summary_label.pack(anchor="w")

        # Dashboard buttons
        button_frame = tk.Frame(
            self.root,
            bg="#202020"
        )
        button_frame.pack(fill="x", padx=15, pady=15)

        ttk.Button(
            button_frame,
            text="Refresh",
            command=self.refresh_data
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Export Excel",
            command=self.export_excel
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Export PDF",
            command=self.export_pdf
        ).pack(side="left", padx=5)

        # Trades table
        columns = (
            "trade_id",
            "symbol",
            "direction",
            "status",
            "entry_price",
            "exit_price",
            "net_pnl"
        )

        self.trade_table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings"
        )

        headings = {
            "trade_id": "Trade ID",
            "symbol": "Symbol",
            "direction": "Direction",
            "status": "Status",
            "entry_price": "Entry",
            "exit_price": "Exit",
            "net_pnl": "Net P&L"
        }

        for column, heading in headings.items():
            self.trade_table.heading(
                column,
                text=heading
            )
            self.trade_table.column(
                column,
                width=130
            )

        self.trade_table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    def refresh_data(self):
        try:
            summary = get_performance_summary()

            self.summary_label.config(
                text=(
                    f"Total trades: {summary['total_trades']}    "
                    f"Winning: {summary['winning_trades']}    "
                    f"Losing: {summary['losing_trades']}\n"
                    f"Win rate: {summary['win_rate']:.2f}%    "
                    f"Net profit: {summary['net_profit']}    "
                    f"Profit factor: {summary['profit_factor']}"
                )
            )

            # Clear existing table rows
            for item in self.trade_table.get_children():
                self.trade_table.delete(item)

            # Load trades
            for trade in get_trades():
                self.trade_table.insert(
                    "",
                    "end",
                    values=(
                        trade["trade_id"],
                        trade["symbol"],
                        trade["direction"],
                        trade["status"],
                        trade["entry_price"],
                        trade["exit_price"],
                        trade["net_pnl"]
                    )
                )

        except Exception as error:
            messagebox.showerror(
                "Dashboard Error",
                str(error)
            )

    def export_excel(self):
        try:
            path = export_trades_to_excel()

            messagebox.showinfo(
                "Export",
                f"Excel report saved:\n{path}"
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )

    def export_pdf(self):
        try:
            path = export_trades_to_pdf()

            messagebox.showinfo(
                "Export",
                f"PDF report saved:\n{path}"
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )


def run_dashboard():
    root = tk.Tk()
    TradingDashboard(root)
    root.mainloop()


if __name__ == "__main__":
    run_dashboard()
