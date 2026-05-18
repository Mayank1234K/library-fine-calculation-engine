import pandas as pd
from datetime import datetime
import os

FINE_PER_DAY = 20
ALLOWED_DAYS = 5


def load_books(book_file):
    books_df = pd.read_csv(book_file)
    return set(books_df["book_id"].astype(str))


def process_records(book_file, borrow_file):
    valid_books = load_books(book_file)

    records_df = pd.read_csv(borrow_file)

    fine_rows = []
    usage_summary = {}

    for _, row in records_df.iterrows():
        book_id = str(row["book_id"])

        # Reject invalid book
        if book_id not in valid_books:
            continue

        try:
            borrow_date = datetime.strptime(
                str(row["borrow_date"]), "%Y-%m-%d"
            )
            return_date = datetime.strptime(
                str(row["return_date"]), "%Y-%m-%d"
            )
        except ValueError:
            continue

        days_used = (return_date - borrow_date).days

        if days_used < 0:
            continue

        extra_days = max(0, days_used - ALLOWED_DAYS)
        fine = extra_days * FINE_PER_DAY

        late_flag = "YES" if fine > 0 else "NO"

        fine_rows.append({
            "user_id": row["user_id"],
            "book_id": book_id,
            "borrow_date": row["borrow_date"],
            "return_date": row["return_date"],
            "days_used": days_used,
            "fine": fine,
            "late_return": late_flag
        })

        usage_summary[book_id] = usage_summary.get(book_id, 0) + 1

    fine_df = pd.DataFrame(fine_rows)

    summary_rows = [
        {"book_id": bid, "times_borrowed": count}
        for bid, count in usage_summary.items()
    ]

    summary_df = pd.DataFrame(summary_rows)

    os.makedirs("outputs", exist_ok=True)

    fine_df.to_csv("outputs/fine_report.csv", index=False)
    summary_df.to_csv("outputs/book_usage_summary.csv", index=False)

    return fine_df, summary_df


if __name__ == "__main__":
    process_records(
        "data/books.csv",
        "data/borrow_records.csv"
    )