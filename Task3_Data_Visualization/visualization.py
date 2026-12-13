from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")


BASE_DIR = Path(__file__).resolve().parent
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "Diwali_Sales_Data.csv"

FALLBACK_CLEAN_PATH = BASE_DIR.parent / "Task2_Exploratory_Data_Analysis" / "data" / "cleaned" / "diwali_sales_cleaned.csv"
FIGURES_DIR = BASE_DIR / "outputs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

def _read_csv_with_fallback(path: Path) -> pd.DataFrame:
    for enc in ("utf-8", "cp1252", "latin1"):
        try:
            df = pd.read_csv(path, encoding=enc)
            df.columns = (
                df.columns.astype(str)
                .str.strip()
                .str.lower()
                .str.replace(r"[^a-z0-9]+", "_", regex=True)
                .str.strip("_")
            )
            return df
        except UnicodeDecodeError:
            continue
    return pd.read_csv(path, encoding="latin1", encoding_errors="replace")


def load_dataset() -> pd.DataFrame:
    if RAW_DATA_PATH.exists():
        return _read_csv_with_fallback(RAW_DATA_PATH)
    if FALLBACK_CLEAN_PATH.exists():
        return _read_csv_with_fallback(FALLBACK_CLEAN_PATH)
    raise FileNotFoundError("Place a CSV at data/raw/sales_data.csv or generate Task 2's cleaned dataset first.")



def build_visuals(df: pd.DataFrame) -> None:
    # 1. Top Product Categories by Total Spend (Horizontal Bar Chart)
    if {"product_category", "amount"}.issubset(df.columns):
        top_cats = (
            df.groupby("product_category", as_index=False)["amount"]
            .sum()
            .sort_values("amount", ascending=False)
            .head(8)
            .sort_values("amount", ascending=True)
        )
        plt.figure(figsize=(10, 5.5))
        bars = plt.barh(top_cats["product_category"], top_cats["amount"] / 1e6, color="#2563EB")
        plt.title("Top 8 Product Categories by Total Spend", fontsize=13, fontweight="bold", pad=12)
        plt.xlabel("Total Spend (Millions)")
        plt.ylabel("Product Category")
        for bar in bars:
            w = bar.get_width()
            plt.text(w + 0.4, bar.get_y() + bar.get_height() / 2, f"{w:.1f}M", va="center", fontsize=9)
        plt.tight_layout()
        plt.savefig(FIGURES_DIR / "top_categories_spend.png", dpi=300)
        plt.close()

    # 2. Spend Distribution by Age Group & Gender (Grouped Bar / Box Visual)
    if {"age_group", "gender", "amount"}.issubset(df.columns):
        age_order = ["0-17", "18-25", "26-35", "36-45", "46-50", "51-55", "55+"]
        present_ages = [a for a in age_order if a in df["age_group"].unique()]
        grp = (
            df[df["age_group"].isin(present_ages)]
            .groupby(["age_group", "gender"], as_index=False)["amount"]
            .sum()
        )
        plt.figure(figsize=(10, 5.5))
        ax = sns.barplot(data=grp, x="age_group", y="amount", hue="gender", order=present_ages)
        ax.set_ylabel("Total Spend")
        ax.set_xlabel("Age Group")
        ax.set_title("Total Spend Across Age Groups by Gender", fontsize=13, fontweight="bold", pad=12)
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.savefig(FIGURES_DIR / "spend_by_age_gender.png", dpi=300)
        plt.close()

    # 3. Top 10 States by Order Volume & Revenue
    if {"state", "orders"}.issubset(df.columns):
        top_states = (
            df.groupby("state", as_index=False)["orders"]
            .sum()
            .sort_values("orders", ascending=False)
            .head(10)
        )
        plt.figure(figsize=(10, 5.5))
        sns.barplot(data=top_states, x="orders", y="state", color="#0D9488")
        plt.title("Top 10 States by Total Orders", fontsize=13, fontweight="bold", pad=12)
        plt.xlabel("Total Orders")
        plt.ylabel("State")
        plt.tight_layout()
        plt.savefig(FIGURES_DIR / "top_states_orders.png", dpi=300)
        plt.close()


if __name__ == "__main__":
    data = load_dataset()
    build_visuals(data)
    print(f"Charts saved to: {FIGURES_DIR}")