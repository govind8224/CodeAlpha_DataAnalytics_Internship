#!/usr/bin/env python3
"""
Data Visualization Studio - Complete Visualization, .ipynb, README & ZIP Generator
Usage:
    python scripts/viz_pipeline.py \
        --input data/cleaned/diwali_sales_data_cleaned.csv \
        --out-dir ./Task3_Data_Visualization \
        --project-title "CodeAlpha Data Analytics Internship — Task 3: Data Visualization" \
        --perspective "Visual storytelling across product categories, customer segments, and regions" \
        --task-brief "Create clear, informative visualizations to highlight key patterns and trends."
"""

import argparse
import json
import math
import os
import re
import subprocess
import zipfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def to_snake_case(name: str) -> str:
    s = str(name).strip()
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()
    return s or "col"


def _is_id_col(col: str) -> bool:
    return col == "id" or col.endswith("_id") or col.startswith("id_")


def load_cleaned_data(file_path: str) -> tuple[pd.DataFrame, str]:
    ext = Path(file_path).suffix.lower()
    if ext in (".xlsx", ".xls"):
        xls = pd.ExcelFile(file_path)
        return pd.read_excel(xls, sheet_name=xls.sheet_names[0]), "excel"
    if ext == ".parquet":
        return pd.read_parquet(file_path), "parquet"
    if ext == ".json":
        return pd.read_json(file_path), "json"

    sep = "\t" if ext == ".tsv" else ","
    for enc in ["utf-8", "utf-8-sig", "latin1", "cp1252"]:
        try:
            df = pd.read_csv(file_path, encoding=enc, sep=sep)
            return df, enc
        except Exception:
            continue
    raise RuntimeError(f"Unable to load file: {file_path}")


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    seen = {}
    cols = []
    for c in out.columns:
        base = to_snake_case(c)
        if base in seen:
            seen[base] += 1
            name = f"{base}_{seen[base]}"
        else:
            seen[base] = 0
            name = base
        cols.append(name)
    out.columns = cols
    return out


def select_columns(df: pd.DataFrame, target_col: str | None = None) -> dict:
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    analytical_nums = [c for c in num_cols if not _is_id_col(c)]
    cat_cols = [c for c in df.columns if c not in num_cols and not _is_id_col(c)]
    valid_cats = [c for c in cat_cols if 2 <= df[c].nunique(dropna=True) <= 30]

    primary_metric = None
    if target_col:
        norm_t = to_snake_case(target_col)
        if norm_t in num_cols:
            primary_metric = norm_t
    if not primary_metric and analytical_nums:
        primary_metric = analytical_nums[-1]
    elif not primary_metric and num_cols:
        primary_metric = num_cols[-1]

    return {
        "primary_metric": primary_metric,
        "analytical_nums": analytical_nums,
        "valid_cats": valid_cats,
    }


def generate_charts(df: pd.DataFrame, cols_info: dict, charts_dir: Path) -> tuple[list[str], dict]:
    charts_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="deep")
    plt.rcParams["figure.dpi"] = 150

    metric = cols_info["primary_metric"]
    num_cols = cols_info["analytical_nums"]
    cat_cols = cols_info["valid_cats"]
    saved = []
    insights = {}

    # 1. Distribution + Boxplot of Primary Metric
    if metric:
        s = df[metric].dropna()
        med_val = float(s.median())
        mean_val = float(s.mean())
        q1, q3 = np.percentile(s, [25, 75])
        iqr_val = float(q3 - q1)
        upper_fence = float(q3 + 1.5 * iqr_val)
        outlier_cnt = int((s > upper_fence).sum())

        fig, (ax_box, ax_hist) = plt.subplots(
            2, 1, figsize=(9.5, 5.6), sharex=True, gridspec_kw={"height_ratios": [0.24, 0.76]}
        )
        sns.boxplot(x=s, ax=ax_box, color="#2563eb")
        ax_box.set(xlabel="", title=f"Distribution & Outlier Boxplot: {metric}")
        sns.histplot(s, bins=35, kde=True, ax=ax_hist, color="#0f766e")
        ax_hist.axvline(med_val, color="#dc2626", linestyle="--", linewidth=1.5, label=f"Median: {med_val:,.2f}")
        ax_hist.axvline(mean_val, color="#1e293b", linestyle=":", linewidth=1.5, label=f"Mean: {mean_val:,.2f}")
        ax_hist.set(xlabel=metric, ylabel="Frequency")
        ax_hist.legend(loc="upper right")
        plt.tight_layout()
        p1 = charts_dir / "01_distribution_overview.png"
        fig.savefig(p1, bbox_inches="tight")
        plt.close(fig)
        saved.append(p1.name)
        insights["distribution"] = {
            "count": int(len(s)),
            "mean": round(mean_val, 2),
            "median": round(med_val, 2),
            "iqr": round(iqr_val, 2),
            "skewness": round(float(s.skew()), 3),
            "upper_outliers": outlier_cnt,
        }

    # 2. Top Category Ranked Bar Chart
    if metric and cat_cols:
        c0 = cat_cols[0]
        total_m = float(df[metric].sum()) or 1.0
        agg0 = (
            df.groupby(c0, dropna=True)[metric]
            .agg(total="sum", median="median", count="count")
            .sort_values("total", ascending=False)
            .head(8)
        )
        fig, ax = plt.subplots(figsize=(9.5, 5.0))
        sns.barplot(x=agg0["total"], y=agg0.index.astype(str), ax=ax, color="#1d4ed8")
        ax.set_title(f"Top {c0} Segments by Total {metric}", fontsize=13, fontweight="bold")
        ax.set_xlabel(f"Total {metric}")
        ax.set_ylabel(c0)
        for i, (_, row) in enumerate(agg0.iterrows()):
            share = row["total"] / total_m * 100
            ax.text(row["total"], i, f"  {row['total']:,.0f} ({share:.1f}%)", va="center", fontsize=8.5)
        ax.set_xlim(0, agg0["total"].max() * 1.22)
        plt.tight_layout()
        p2 = charts_dir / "02_top_segments_comparison.png"
        fig.savefig(p2, bbox_inches="tight")
        plt.close(fig)
        saved.append(p2.name)
        top_label = str(agg0.index[0])
        insights["top_segment"] = {
            "column": c0,
            "leader": top_label,
            "total": round(float(agg0.iloc[0]["total"]), 2),
            "share_pct": round(float(agg0.iloc[0]["total"] / total_m * 100), 2),
            "median": round(float(agg0.iloc[0]["median"]), 2),
        }

    # 3. Two-Panel Cross-Segment Breakdown
    if metric and len(cat_cols) >= 2:
        c1, c2 = cat_cols[0], cat_cols[1]
        fig, axes = plt.subplots(1, 2, figsize=(12, 5.0))
        colors = ["#1e3a5f", "#0f766e"]
        for idx, col_name in enumerate([c1, c2]):
            sub = (
                df.groupby(col_name, dropna=True)[metric]
                .sum()
                .sort_values(ascending=False)
                .head(6)
            )
            sns.barplot(x=sub.values, y=sub.index.astype(str), ax=axes[idx], color=colors[idx])
            axes[idx].set_title(f"Top 6 {col_name} by {metric}", fontsize=11.5, fontweight="bold")
            axes[idx].set_xlabel(f"Total {metric}")
            axes[idx].set_ylabel("")
            sns.despine(ax=axes[idx])
        plt.tight_layout()
        p3 = charts_dir / "03_segment_cross_breakdown.png"
        fig.savefig(p3, bbox_inches="tight")
        plt.close(fig)
        saved.append(p3.name)

    # 4. Spearman Correlation Heatmap
    if len(num_cols) >= 2:
        corr = df[num_cols].corr(method="spearman")
        fig, ax = plt.subplots(figsize=(7.5, 5.5))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, vmin=-1, vmax=1, ax=ax)
        ax.set_title("Spearman Rank Correlation Matrix", fontsize=12.5, fontweight="bold")
        plt.tight_layout()
        p4 = charts_dir / "04_correlation_heatmap.png"
        fig.savefig(p4, bbox_inches="tight")
        plt.close(fig)
        saved.append(p4.name)

    # Optional Interactive Plotly HTML
    try:
        import plotly.express as px
        if metric and cat_cols:
            c0 = cat_cols[0]
            p_df = df.groupby(c0, dropna=True)[metric].agg(total="sum", median="median", count="count").reset_index().sort_values("total", ascending=False).head(10)
            pfig = px.bar(p_df, x=c0, y="total", color="median", title=f"Interactive {c0} Breakdown by {metric}", template="plotly_white")
            pfig.write_html(str(charts_dir / "interactive_overview.html"), include_plotlyjs="cdn")
            saved.append("interactive_overview.html")
    except Exception:
        pass

    return saved, insights


def build_viz_notebook(
    dataset_name: str,
    rel_data_path: str,
    cols_info: dict,
    insights: dict,
    nb_path: Path,
    project_title: str,
    perspective: str,
    task_brief: str,
) -> bool:
    metric = cols_info["primary_metric"]
    num_cols = cols_info["analytical_nums"]
    cat_cols = cols_info["valid_cats"]

    def md(text: str) -> dict:
        return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.splitlines()]}

    def code(src: str) -> dict:
        return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in src.splitlines()]}

    cells = [
        md(
            f"# {project_title}\n\n"
            f"**Dataset:** `{dataset_name}`  \n"
            f"**Perspective:** {perspective}\n\n"
            + (f"**Task Brief:** {task_brief}\n" if task_brief else "")
        ),
        code(
            "import pandas as pd\n"
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n"
            "import seaborn as sns\n\n"
            "sns.set_theme(style='whitegrid', palette='deep')\n"
            f"df = pd.read_csv(r'{rel_data_path}')\n"
            "print(f'Shape: {df.shape[0]:,} rows x {df.shape[1]} columns')\n"
            "df.head()"
        ),
        md(
            "### Dataset Verification Takeaway\n"
            f"- Verified **{df.shape[0] if False else insights.get('distribution', {}).get('count', 'clean')}** non-null primary records ready for visual exploration."
        ),
    ]

    if metric:
        d_info = insights.get("distribution", {})
        cells.extend([
            code(
                f"s = df['{metric}'].dropna()\n"
                "fig, (ax_box, ax_hist) = plt.subplots(2, 1, figsize=(9.5, 5.2), sharex=True, gridspec_kw={'height_ratios': [0.24, 0.76]})\n"
                "sns.boxplot(x=s, ax=ax_box, color='#2563eb')\n"
                f"ax_box.set(xlabel='', title='Distribution & Outlier Boxplot: {metric}')\n"
                "sns.histplot(s, bins=35, kde=True, ax=ax_hist, color='#0f766e')\n"
                "ax_hist.axvline(s.median(), color='#dc2626', linestyle='--', label=f\"Median: {s.median():,.2f}\")\n"
                "ax_hist.legend()\n"
                "plt.tight_layout()\n"
                "plt.show()"
            ),
            md(
                "### Distribution & Outlier Insights\n"
                f"- **`{metric}`** has a mean of **{d_info.get('mean', 'N/A')}**, median of **{d_info.get('median', 'N/A')}**, "
                f"IQR of **{d_info.get('iqr', 'N/A')}**, skewness of **{d_info.get('skewness', 'N/A')}**, and **{d_info.get('upper_outliers', 0)}** upper-fence outliers."
            ),
        ])

    if metric and cat_cols:
        c0 = cat_cols[0]
        t_info = insights.get("top_segment", {})
        cells.extend([
            code(
                f"agg = df.groupby('{c0}', dropna=True)['{metric}'].agg(total='sum', median='median', count='count').sort_values('total', ascending=False).head(8)\n"
                "fig, ax = plt.subplots(figsize=(9.5, 4.8))\n"
                f"sns.barplot(x=agg['total'], y=agg.index.astype(str), ax=ax, color='#1d4ed8')\n"
                f"ax.set_title('Top {c0} by Total {metric}', fontweight='bold')\n"
                "plt.tight_layout()\n"
                "plt.show()\n"
                "agg"
            ),
            md(
                f"### Segment Leadership Insights (`{c0}`)\n"
                f"- **`{t_info.get('leader', 'Top segment')}`** leads total `{metric}` (**{t_info.get('total', 'N/A')}**, **{t_info.get('share_pct', 'N/A')}%** share) with a per-record median of **{t_info.get('median', 'N/A')}**."
            ),
        ])

    if len(num_cols) >= 2:
        cells.extend([
            code(
                f"corr = df[{num_cols!r}].corr(method='spearman')\n"
                "fig, ax = plt.subplots(figsize=(7.5, 5.2))\n"
                "sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, vmin=-1, vmax=1, ax=ax)\n"
                "ax.set_title('Spearman Correlation Heatmap', fontweight='bold')\n"
                "plt.tight_layout()\n"
                "plt.show()"
            ),
            md(
                "### Correlation Insights\n"
                "- Rank-order Spearman correlations help identify monotonic relationships without distortion from skewed values."
            ),
        ])

    nb_obj = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
        "cells": cells,
    }
    nb_path.parent.mkdir(parents=True, exist_ok=True)
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb_obj, f, indent=1, ensure_ascii=False)

    try:
        r = subprocess.run(
            ["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", str(nb_path.name)],
            cwd=str(nb_path.parent),
            capture_output=True,
            text=True,
            timeout=120,
        )
        return r.returncode == 0
    except Exception:
        return False


def write_readme(
    dataset_name: str,
    slug: str,
    shape: tuple[int, int],
    insights: dict,
    chart_files: list[str],
    readme_path: Path,
    project_title: str,
    perspective: str,
    task_brief: str,
) -> None:
    lines = [
        f"# {project_title}",
        "",
        f"**Dataset:** `{dataset_name}` ({shape[0]:,} rows × {shape[1]} columns)  ",
        f"**Perspective:** {perspective}",
        "",
    ]
    if task_brief:
        lines.extend(["## Task Brief", "", task_brief, ""])

    lines.extend(["## Key Visual Highlights", ""])
    if "distribution" in insights:
        d = insights["distribution"]
        lines.append(f"- **Primary Distribution:** Mean = **{d['mean']:,}**, Median = **{d['median']:,}**, IQR = **{d['iqr']:,}**, Skewness = **{d['skewness']}**, Upper Outliers = **{d['upper_outliers']}**.")
    if "top_segment" in insights:
        t = insights["top_segment"]
        lines.append(f"- **Leading `{t['column']}` Segment:** **`{t['leader']}`** accounts for **{t['share_pct']}%** (**{t['total']:,}**, median = **{t['median']:,}**).")

    pngs = [c for c in chart_files if c.endswith(".png")]
    if pngs:
        lines.extend(["", "## Charts", ""])
        for p in pngs:
            title = p.replace(".png", "").replace("_", " ").title()
            lines.extend([f"### {title}", f"![{title}](charts/{p})", ""])

    if "interactive_overview.html" in chart_files:
        lines.extend(["## Interactive Chart", "", "- Open `charts/interactive_overview.html` in any web browser for interactive hover and zoom exploration.", ""])

    lines.extend([
        "## Folder Structure",
        "",
        "```text",
        "├── charts/",
        "├── notebooks/",
        f"│   └── {slug}_visualization.ipynb",
        "├── scripts/",
        "│   └── viz_pipeline.py",
        "└── README.md",
        "```",
    ])
    readme_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def package_zip(out_dir: Path, zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(out_dir):
            for fn in files:
                full = Path(root) / fn
                if full.resolve() == zip_path.resolve():
                    continue
                arc = os.path.relpath(full, out_dir.parent)
                zf.write(full, arcname=arc)


def run_viz_pipeline(
    input_path: str,
    out_dir: str,
    project_title: str = "Dataset Visualization Project",
    perspective: str = "Clear visual storytelling and key segment insights",
    task_brief: str = "",
    target_col: str | None = None,
) -> dict:
    in_file = Path(input_path)
    out = Path(out_dir)
    slug = to_snake_case(in_file.stem)

    df_raw, _ = load_cleaned_data(str(in_file))
    df = normalize_columns(df_raw)
    cols_info = select_columns(df, target_col=target_col)
    chart_files, insights = generate_charts(df, cols_info, out / "charts")

    nb_path = out / "notebooks" / f"{slug}_visualization.ipynb"
    rel_data = os.path.relpath(in_file.resolve(), nb_path.parent).replace("\\", "/")
    executed = build_viz_notebook(
        in_file.name, rel_data, cols_info, insights, nb_path, project_title, perspective, task_brief
    )

    readme_path = out / "README.md"
    write_readme(in_file.name, slug, df.shape, insights, chart_files, readme_path, project_title, perspective, task_brief)

    zip_path = out.parent / f"{out.name}_visualization_package.zip"
    package_zip(out, zip_path)

    return {
        "status": "success",
        "shape": list(df.shape),
        "charts": chart_files,
        "notebook": str(nb_path),
        "notebook_executed": executed,
        "readme": str(readme_path),
        "zip_package": str(zip_path),
    }


def main():
    parser = argparse.ArgumentParser(description="Data Visualization Studio Pipeline")
    parser.add_argument("--input", required=True, help="Path to cleaned dataset (CSV/Excel/Parquet/JSON)")
    parser.add_argument("--out-dir", default="./visualization_output", help="Output folder")
    parser.add_argument("--project-title", default="Dataset Visualization Project")
    parser.add_argument("--perspective", default="Clear visual storytelling and key segment insights")
    parser.add_argument("--task-brief", default="")
    parser.add_argument("--target-col", default=None)
    args = parser.parse_args()

    res = run_viz_pipeline(
        input_path=args.input,
        out_dir=args.out_dir,
        project_title=args.project_title,
        perspective=args.perspective,
        task_brief=args.task_brief,
        target_col=args.target_col,
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
