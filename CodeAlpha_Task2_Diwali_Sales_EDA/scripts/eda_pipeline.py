#!/usr/bin/env python3
"""
Senior Data Analyst & Data Engineer Studio (v5)
Universal EDA, Pre-Analysis Business Question Engine, Executed .ipynb Notebook,
Custom README & Clean Bonus PDF Report Generator

Usage:
    python scripts/eda_pipeline.py \
        --input data/raw/dataset.csv \
        --out-dir ./project_output \
        --project-title "CodeAlpha Data Analytics Internship — Task 2: Exploratory Data Analysis (EDA)" \
        --perspective "CodeAlpha Internship Task 2: Ask meaningful questions, explore data structure, uncover trends/patterns/anomalies, test hypotheses, and flag data issues" \
        --task-brief "TASK 2: Exploratory Data Analysis (EDA)..." \
        --target-col "amount"
"""

import argparse
import base64
import html
import json
import math
import os
import re
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats


# ============================================================================
# 1. DEFENSIVE DATA LOADING & SNAKE_CASE NORMALIZATION
# ============================================================================
def to_snake_case(name: str) -> str:
    s = str(name).strip()
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()
    return s or "col"


def load_tabular_data(file_path: str) -> tuple[pd.DataFrame, str]:
    ext = Path(file_path).suffix.lower()
    if ext in (".xlsx", ".xls"):
        return pd.read_excel(file_path), "excel"
    if ext == ".parquet":
        return pd.read_parquet(file_path), "parquet"
    if ext == ".json":
        return pd.read_json(file_path), "json"

    encodings = ["utf-8", "utf-8-sig", "latin1", "cp1252"]
    sep = "\t" if ext == ".tsv" else ","
    last_err = None
    for enc in encodings:
        try:
            df = pd.read_csv(file_path, encoding=enc, sep=sep)
            return df, enc
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Failed to read {file_path} with encodings {encodings}: {last_err}")


# ============================================================================
# 2. SENIOR DATA ENGINEER AUDIT & DETERMINISTIC CLEANING ENGINE
# ============================================================================
def audit_and_clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    raw_rows, raw_cols = df.shape
    audit = {
        "raw_shape": [int(raw_rows), int(raw_cols)],
        "dropped_empty_or_unnamed_cols": [],
        "coerced_numeric_cols": [],
        "cleaned_whitespace_artifacts": 0,
        "duplicate_rows_removed": 0,
        "missing_before": {str(k): int(v) for k, v in df.isna().sum().items() if v > 0},
        "column_mapping": {},
    }

    cleaned = df.copy()

    # Drop completely empty columns or unnamed index columns
    cols_to_drop = []
    for col in cleaned.columns:
        col_str = str(col).strip()
        if cleaned[col].isna().all() or re.match(r"^unnamed:\s*\d+$", col_str, re.I):
            cols_to_drop.append(col)
    if cols_to_drop:
        cleaned = cleaned.drop(columns=cols_to_drop)
        audit["dropped_empty_or_unnamed_cols"] = [str(c) for c in cols_to_drop]

    # Normalize column names to unique snake_case
    seen = {}
    new_cols = []
    for col in cleaned.columns:
        base = to_snake_case(col)
        if base in seen:
            seen[base] += 1
            unique_name = f"{base}_{seen[base]}"
        else:
            seen[base] = 0
            unique_name = base
        new_cols.append(unique_name)
        audit["column_mapping"][str(col)] = unique_name
    cleaned.columns = new_cols

    # Trim whitespace, replace \xa0 non-breaking spaces, normalize null tokens, coerce numeric strings
    obj_cols = cleaned.select_dtypes(include=["object", "string"]).columns
    ws_fixes = 0
    for c in obj_cols:
        def _clean_str(val):
            nonlocal ws_fixes
            if isinstance(val, str):
                fixed = val.replace("\xa0", " ").strip()
                if fixed != val:
                    ws_fixes += 1
                return fixed
            return val

        cleaned[c] = cleaned[c].apply(_clean_str)
        cleaned[c] = cleaned[c].replace({"": np.nan, "NA": np.nan, "N/A": np.nan, "null": np.nan, "None": np.nan})

        non_null = cleaned[c].dropna()
        if len(non_null) > 0:
            stripped = non_null.astype(str).str.replace(r"[$,₹€£,\s]", "", regex=True)
            numeric_try = pd.to_numeric(stripped, errors="coerce")
            if numeric_try.notna().mean() >= 0.90:
                full_stripped = cleaned[c].astype(str).str.replace(r"[$,₹€£,\s]", "", regex=True)
                cleaned[c] = pd.to_numeric(full_stripped, errors="coerce")
                audit["coerced_numeric_cols"].append(c)

    audit["cleaned_whitespace_artifacts"] = ws_fixes

    # Drop exact duplicates
    dup_count = int(cleaned.duplicated().sum())
    if dup_count > 0:
        cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    audit["duplicate_rows_removed"] = dup_count

    audit["cleaned_shape"] = [int(cleaned.shape[0]), int(cleaned.shape[1])]
    audit["missing_after"] = {str(k): int(v) for k, v in cleaned.isna().sum().items() if v > 0}
    return cleaned, audit


# ============================================================================
# 3. PRE-ANALYSIS MEANINGFUL BUSINESS QUESTIONS ENGINE (BEFORE ANALYSIS)
# ============================================================================
def generate_pre_analysis_questions(df: pd.DataFrame, primary_metric: str | None, cat_cols: list[str], num_cols: list[str]) -> list[dict]:
    metric_label = f"`{primary_metric}`" if primary_metric else "the primary target variable"
    seg_cols = [c for c in cat_cols if 2 <= df[c].nunique(dropna=True) <= 30]
    seg_preview = ", ".join(f"`{c}`" for c in seg_cols[:4]) if seg_cols else "key categorical segments"
    num_preview = ", ".join(f"`{c}`" for c in num_cols[:4]) if num_cols else "numeric features"

    return [
        {
            "id": 1,
            "theme": "Segment Volume vs. Ticket-Size Drivers",
            "question": f"Which segments across {seg_preview} generate the largest share of {metric_label}, and is their leadership driven by higher transaction frequency or larger per-record ticket size?",
        },
        {
            "id": 2,
            "theme": "Distributions & Multi-Modal Price/Value Tiers",
            "question": f"Are {num_preview} normally distributed or skewed/multi-modal across distinct operational tiers, requiring non-parametric rank statistics?",
        },
        {
            "id": 3,
            "theme": "Feature Relationships & Statistical Significance",
            "question": f"Do continuous variables correlate monotonically with {metric_label}, and do group differences across {seg_preview} remain statistically significant at alpha = 0.05?",
        },
        {
            "id": 4,
            "theme": "Anomaly & Outlier Root-Cause Attribution",
            "question": f"Are IQR outliers in {num_preview} caused by corrupted data-entry errors, or do they trace cleanly to legitimate high-value categories/cohorts?",
        },
        {
            "id": 5,
            "theme": "Data Quality & Modeling Readiness",
            "question": "What structural data issues (encoding artifacts, null targets, rounding precision, or skew) must be resolved before downstream ML modeling or BI dashboarding?",
        },
    ]


# ============================================================================
# 4. STATISTICAL PROFILING, OUTLIER ATTRIBUTION & DATA ISSUES CHECKLIST
# ============================================================================
def _is_id_column(col_name: str) -> bool:
    return col_name == "id" or col_name.endswith("_id") or col_name.startswith("id_")


def profile_dataset(df: pd.DataFrame, target_col: str | None = None) -> dict:
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    analytical_num_cols = [c for c in num_cols if not _is_id_column(c)]
    cat_cols = [c for c in df.columns if c not in num_cols and not _is_id_column(c)]

    primary_metric = None
    if target_col:
        norm_target = to_snake_case(target_col)
        if norm_target in num_cols:
            primary_metric = norm_target
    if not primary_metric and analytical_num_cols:
        primary_metric = analytical_num_cols[-1]
    elif not primary_metric and num_cols:
        primary_metric = num_cols[-1]

    pre_questions = generate_pre_analysis_questions(df, primary_metric, cat_cols, analytical_num_cols or num_cols)

    numeric_summary = {}
    for c in num_cols:
        s = df[c].dropna()
        if s.empty:
            continue
        q1, med, q3 = np.percentile(s, [25, 50, 75])
        iqr = q3 - q1
        low_fence = q1 - 1.5 * iqr
        high_fence = q3 + 1.5 * iqr
        outlier_mask = (s < low_fence) | (s > high_fence)
        outliers = int(outlier_mask.sum())
        skew_val = float(s.skew()) if len(s) > 2 else 0.0

        # Attribute outliers to best matching categorical driver
        outlier_drivers = {}
        if outliers > 0 and cat_cols:
            out_idx = s[outlier_mask].index
            best_col = None
            best_top_share = -1.0
            for cc in cat_cols:
                if 2 <= df[cc].nunique(dropna=True) <= 25:
                    vc_out = df.loc[out_idx, cc].value_counts()
                    if not vc_out.empty:
                        share = vc_out.iloc[0] / len(out_idx)
                        if share > best_top_share:
                            best_top_share = share
                            best_col = cc
            if best_col:
                vc_out = df.loc[out_idx, best_col].value_counts().head(3).to_dict()
                outlier_drivers[best_col] = {str(k): int(v) for k, v in vc_out.items()}

        numeric_summary[c] = {
            "count": int(len(s)),
            "sum": round(float(s.sum()), 2),
            "mean": round(float(s.mean()), 4),
            "std": round(float(s.std()), 4) if len(s) > 1 else 0.0,
            "min": round(float(s.min()), 4),
            "q1": round(float(q1), 4),
            "median": round(float(med), 4),
            "q3": round(float(q3), 4),
            "max": round(float(s.max()), 4),
            "iqr": round(float(iqr), 4),
            "skewness": round(skew_val, 4),
            "iqr_outlier_count": outliers,
            "upper_fence": round(float(high_fence), 4),
            "outlier_drivers": outlier_drivers,
        }

    categorical_summary = {}
    for c in cat_cols:
        vc = df[c].dropna().value_counts()
        if vc.empty:
            continue
        top_items = [
            {"value": str(k), "count": int(v), "pct": round(float(v / len(df) * 100), 2)}
            for k, v in vc.head(5).items()
        ]
        metric_breakdown = {}
        if primary_metric and 2 <= df[c].nunique(dropna=True) <= 30:
            total_metric = float(df[primary_metric].sum()) or 1.0
            grp = df.groupby(c, dropna=True)[primary_metric].agg(["sum", "mean", "median", "count"]).sort_values("sum", ascending=False)
            metric_breakdown = {
                str(idx): {
                    "sum": round(float(row["sum"]), 2),
                    "share_pct": round(float(row["sum"] / total_metric * 100), 2),
                    "mean": round(float(row["mean"]), 2),
                    "median": round(float(row["median"]), 2),
                    "count": int(row["count"]),
                }
                for idx, row in grp.head(6).iterrows()
            }
        categorical_summary[c] = {
            "unique_count": int(df[c].nunique(dropna=True)),
            "top_values": top_items,
            "primary_metric_by_category": metric_breakdown,
        }

    # Correlations (using analytical numeric columns, excluding pure IDs)
    corr_cols = analytical_num_cols if len(analytical_num_cols) >= 2 else num_cols
    top_correlations = []
    if len(corr_cols) >= 2:
        corr_p = df[corr_cols].corr(method="pearson")
        corr_s = df[corr_cols].corr(method="spearman")
        for i in range(len(corr_cols)):
            for j in range(i + 1, len(corr_cols)):
                c1, c2 = corr_cols[i], corr_cols[j]
                pv = corr_p.loc[c1, c2]
                sv = corr_s.loc[c1, c2]
                if not (math.isnan(pv) or math.isnan(sv)):
                    top_correlations.append({
                        "feature_a": c1,
                        "feature_b": c2,
                        "pearson_r": round(float(pv), 4),
                        "spearman_rho": round(float(sv), 4),
                    })
        top_correlations.sort(key=lambda x: abs(x["spearman_rho"]), reverse=True)

    # Non-parametric group hypothesis tests across all categorical columns (2 to 25 groups)
    group_tests = []
    if primary_metric:
        for c in cat_cols:
            nunique = df[c].nunique(dropna=True)
            if nunique == 2:
                levels = df[c].dropna().unique()
                g1 = df[df[c] == levels[0]][primary_metric].dropna()
                g2 = df[df[c] == levels[1]][primary_metric].dropna()
                if len(g1) >= 5 and len(g2) >= 5:
                    stat_u, p_val = stats.mannwhitneyu(g1, g2, alternative="two-sided")
                    group_tests.append({
                        "test": "Mann-Whitney U",
                        "grouping_col": c,
                        "group_count": 2,
                        "metric_col": primary_metric,
                        "statistic": round(float(stat_u), 2),
                        "p_value": round(float(p_val), 4),
                        "significant_at_0_05": bool(p_val < 0.05),
                    })
            elif 3 <= nunique <= 25:
                groups = [grp[primary_metric].dropna().values for _, grp in df.groupby(c, dropna=True) if len(grp[primary_metric].dropna()) >= 5]
                if len(groups) >= 3:
                    stat_h, p_val = stats.kruskal(*groups)
                    group_tests.append({
                        "test": "Kruskal-Wallis H",
                        "grouping_col": c,
                        "group_count": int(len(groups)),
                        "metric_col": primary_metric,
                        "statistic": round(float(stat_h), 2),
                        "p_value": round(float(p_val), 4),
                        "significant_at_0_05": bool(p_val < 0.05),
                    })
        group_tests.sort(key=lambda x: (not x["significant_at_0_05"], -x["statistic"]))

    # Data quality & modeling readiness issues checklist
    data_issues = []
    for col, miss_cnt in df.isna().sum().items():
        if miss_cnt > 0:
            pct = round(float(miss_cnt / len(df) * 100), 2)
            data_issues.append(f"Missing Values in `{col}`: {int(miss_cnt):,} rows ({pct}%) require pairwise exclusion in EDA and group-median imputation or dropping before supervised ML.")
    if primary_metric and pd.api.types.is_float_dtype(df[primary_metric]):
        non_int = df[primary_metric].dropna()[df[primary_metric].dropna() % 1 != 0]
        if 0 < len(non_int) < len(df) * 0.05:
            data_issues.append(f"Fractional Precision Anomaly in `{primary_metric}`: {len(non_int)} rows have decimal fractions (e.g., {non_int.head(3).round(2).tolist()}) while the remainder are whole numbers; verify tax/discount rounding rules.")
    if primary_metric and abs(numeric_summary.get(primary_metric, {}).get("skewness", 0)) > 0.5:
        sk = numeric_summary[primary_metric]["skewness"]
        data_issues.append(f"Skewed Target Distribution (`{primary_metric}` skewness = {sk}): Avoid Gaussian/OLS linear assumptions; use non-parametric tests and tree-based models (LightGBM, XGBoost, Random Forest).")

    return {
        "pre_analysis_questions": pre_questions,
        "numeric_columns": num_cols,
        "analytical_numeric_columns": analytical_num_cols,
        "categorical_columns": cat_cols,
        "primary_metric": primary_metric,
        "numeric_summary": numeric_summary,
        "categorical_summary": categorical_summary,
        "top_correlations": top_correlations[:10],
        "group_tests": group_tests,
        "data_issues": data_issues,
    }


# ============================================================================
# 5. STATIC HIGH-DPI CHARTS (INCLUDING MULTI-PANEL BUSINESS DRIVERS)
# ============================================================================
def generate_static_charts(df: pd.DataFrame, profile: dict, charts_dir: Path) -> list[str]:
    charts_dir.mkdir(parents=True, exist_ok=True)
    saved_files = []
    sns.set_theme(style="whitegrid", palette="deep")

    corr_cols = profile["analytical_numeric_columns"] if len(profile["analytical_numeric_columns"]) >= 2 else profile["numeric_columns"]
    cat_cols = profile["categorical_columns"]
    primary_metric = profile["primary_metric"]

    if primary_metric:
        fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
        sns.histplot(df[primary_metric].dropna(), kde=True, ax=ax, color="#1f77b4")
        ax.set_title(f"Distribution of {primary_metric}", fontsize=13, fontweight="bold")
        ax.set_xlabel(primary_metric)
        ax.set_ylabel("Frequency")
        plt.tight_layout()
        p1 = charts_dir / "01_primary_distribution.png"
        fig.savefig(p1)
        plt.close(fig)
        saved_files.append(p1.name)

    valid_cats = [c for c in cat_cols if 2 <= df[c].nunique(dropna=True) <= 25]
    if valid_cats and primary_metric:
        cat_col = valid_cats[0]
        top_df = (
            df.groupby(cat_col, dropna=True)[primary_metric]
            .sum()
            .sort_values(ascending=False)
            .head(8)
            .reset_index()
        )
        fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
        sns.barplot(data=top_df, x=primary_metric, y=cat_col, ax=ax, palette="viridis", hue=cat_col, legend=False)
        ax.set_title(f"Top {cat_col} by Total {primary_metric}", fontsize=13, fontweight="bold")
        plt.tight_layout()
        p2 = charts_dir / "02_top_category_breakdown.png"
        fig.savefig(p2)
        plt.close(fig)
        saved_files.append(p2.name)

    if len(corr_cols) >= 2:
        fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
        corr = df[corr_cols].corr(method="spearman")
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
        ax.set_title("Spearman Correlation Matrix", fontsize=13, fontweight="bold")
        plt.tight_layout()
        p3 = charts_dir / "03_correlation_heatmap.png"
        fig.savefig(p3)
        plt.close(fig)
        saved_files.append(p3.name)

    multi_cats = [c for c in cat_cols if 3 <= df[c].nunique(dropna=True) <= 30]
    if len(multi_cats) >= 2 and primary_metric:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5.2), dpi=150)
        palettes = ["#1f3a60", "#0f766e"]
        for idx, cc in enumerate(multi_cats[:2]):
            sub_df = (
                df.groupby(cc, dropna=True)[primary_metric]
                .sum()
                .sort_values(ascending=False)
                .head(6)
                .reset_index()
            )
            sns.barplot(data=sub_df, x=primary_metric, y=cc, ax=axes[idx], color=palettes[idx])
            axes[idx].set_title(f"Top 6 {cc} by {primary_metric}", fontsize=12, fontweight="bold", color=palettes[idx])
            axes[idx].set_ylabel("")
            axes[idx].set_xlabel(f"Total {primary_metric}")
            sns.despine(ax=axes[idx])
        plt.tight_layout()
        p4 = charts_dir / "04_business_drivers.png"
        fig.savefig(p4)
        plt.close(fig)
        saved_files.append(p4.name)

    return saved_files


# ============================================================================
# 6. EXECUTED .IPYNB NOTEBOOK GENERATOR (PRE-ANALYSIS QUESTIONS + OUTPUTS)
# ============================================================================
def build_jupyter_notebook(
    dataset_name: str,
    cleaned_rel_path: str,
    audit: dict,
    profile: dict,
    nb_path: Path,
    project_title: str = "Exploratory Data Analysis",
    perspective: str = "End-to-end data cleaning, statistical profiling, and business insight discovery",
    task_brief: str = "",
) -> bool:
    nb_dict = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.10.0",
            },
        },
        "cells": [],
    }

    def md_cell(text: str) -> dict:
        return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.splitlines()]}

    def code_cell(code: str) -> dict:
        return {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [line + "\n" for line in code.splitlines()],
        }

    primary_metric = profile.get("primary_metric")
    corr_cols = profile["analytical_numeric_columns"] if len(profile["analytical_numeric_columns"]) >= 2 else profile["numeric_columns"]
    cat_cols = [c for c in profile.get("categorical_columns", []) if 2 <= profile["categorical_summary"].get(c, {}).get("unique_count", 0) <= 30]

    q_lines = "\n".join(
        f"{q['id']}. **{q['theme']}:** {q['question']}"
        for q in profile.get("pre_analysis_questions", [])
    )

    cells = []
    task_section = f"**Task Brief:** {task_brief}\n\n" if task_brief else ""
    cells.append(md_cell(
        f"# {project_title} — `{dataset_name}`\n\n"
        f"**Analytical Perspective:** {perspective}\n\n"
        f"{task_section}"
        f"---\n\n"
        f"### Pre-Analysis Meaningful Business Questions\n"
        f"{q_lines}\n\n"
        f"---\n\n"
        f"**Data Engineering Audit Summary:**\n"
        f"- **Raw Shape:** {audit['raw_shape'][0]:,} rows × {audit['raw_shape'][1]} columns\n"
        f"- **Cleaned Shape:** {audit['cleaned_shape'][0]:,} rows × {audit['cleaned_shape'][1]} columns\n"
        f"- **Duplicate Rows Removed:** {audit['duplicate_rows_removed']:,}"
    ))

    cells.append(code_cell(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import plotly.express as px\n"
        "import plotly.io as pio\n"
        "from scipy import stats\n\n"
        "pio.renderers.default = 'notebook_connected'\n\n"
        f"df = pd.read_csv(r'{cleaned_rel_path}')\n"
        "print(f'Loaded dataset: {df.shape[0]:,} rows x {df.shape[1]} columns')\n"
        "schema_df = pd.DataFrame({'dtype': df.dtypes.astype(str), 'non_null': df.notna().sum(), 'nulls': df.isna().sum(), 'n_unique': df.nunique()})\n"
        "print(schema_df.to_string())\n"
        "df.head()"
    ))

    cells.append(md_cell(
        "### Insights — Data Structure & Schema Audit\n"
        f"- All column names are standardized to `snake_case` ({', '.join(f'`{c}`' for c in list(audit['column_mapping'].values()))}).\n"
        f"- Empty/unnamed index columns removed: `{audit['dropped_empty_or_unnamed_cols'] or 'None'}`.\n"
        f"- Whitespace / non-breaking space artifacts cleaned: `{audit['cleaned_whitespace_artifacts']}`."
    ))

    cells.append(code_cell(
        "num_cols = [c for c in df.select_dtypes(include=[np.number]).columns if not (c == 'id' or c.endswith('_id'))]\n"
        "summary = df[num_cols].describe().T\n"
        "summary['median'] = df[num_cols].median()\n"
        "summary['iqr'] = summary['75%'] - summary['25%']\n"
        "summary['skewness'] = df[num_cols].skew()\n"
        "summary.round(3)"
    ))

    num_notes = []
    for col in corr_cols[:4]:
        stats_dict = profile["numeric_summary"][col]
        skew_desc = "right-skewed" if stats_dict["skewness"] > 0.5 else ("left-skewed" if stats_dict["skewness"] < -0.5 else "approximately symmetric")
        driver_info = f" (drivers: {stats_dict['outlier_drivers']})" if stats_dict.get("outlier_drivers") else ""
        num_notes.append(
            f"- **`{col}`**: Mean = `{stats_dict['mean']:,}`, Median = `{stats_dict['median']:,}`, "
            f"IQR = `{stats_dict['iqr']:,}` ({skew_desc}, skewness = `{stats_dict['skewness']}`, "
            f"`{stats_dict['iqr_outlier_count']}` IQR outliers{driver_info})."
        )
    cells.append(md_cell(
        "### Insights — Parametric vs. Non-Parametric Numeric Profile\n"
        + ("\n".join(num_notes) if num_notes else "- No numeric columns detected for univariate profiling.")
    ))

    if primary_metric:
        cells.append(code_cell(
            f"fig_dist = px.histogram(\n"
            f"    df, x='{primary_metric}', marginal='box', nbins=40,\n"
            f"    title='Interactive Distribution & Outlier Boxplot: {primary_metric}',\n"
            f"    template='plotly_white'\n"
            f")\n"
            f"fig_dist.show()"
        ))
        cells.append(md_cell(
            f"### Insights — Distribution & Outlier Interpretation (`{primary_metric}`)\n"
            f"- Inspect the marginal boxplot above to verify upper-fence outliers above `{profile['numeric_summary'][primary_metric]['upper_fence']:,}`.\n"
            "- Because skewed metrics distort arithmetic averages, use **median and IQR** alongside mean when reporting KPIs."
        ))

    if cat_cols and primary_metric:
        cat_c = cat_cols[0]
        cells.append(code_cell(
            f"cat_agg = (\n"
            f"    df.groupby('{cat_c}', dropna=True)['{primary_metric}']\n"
            f"    .agg(total='sum', average='mean', median='median', count='count')\n"
            f"    .sort_values('total', ascending=False)\n"
            f"    .head(10)\n"
            f"    .reset_index()\n"
            f")\n"
            f"fig_cat = px.bar(\n"
            f"    cat_agg, x='{cat_c}', y='total', text_auto='.2s',\n"
            f"    color='average', title='Top {cat_c} Segments by Total & Average {primary_metric}',\n"
            f"    template='plotly_white'\n"
            f")\n"
            f"fig_cat.show()\n"
            f"cat_agg"
        ))
        top_cat_info = profile["categorical_summary"][cat_c]["primary_metric_by_category"]
        top_leader = next(iter(top_cat_info.items()), None)
        leader_line = (
            f"- **`{top_leader[0]}`** leads total `{primary_metric}` (`{top_leader[1]['sum']:,}`, `{top_leader[1]['share_pct']}%` share) with a median of `{top_leader[1]['median']:,}` per record."
            if top_leader
            else f"- Category breakdown highlights key segment concentration across `{cat_c}`."
        )
        cells.append(md_cell(
            f"### Insights — Segment Performance Takeaways (`{cat_c}`)\n"
            f"{leader_line}\n"
            "- Compare total volume (`total`) against per-record value (`average` / `median`) to separate high-volume segments from high-ticket segments."
        ))

    if len(corr_cols) >= 2:
        cells.append(code_cell(
            f"corr_cols = {corr_cols!r}\n"
            "corr_matrix = df[corr_cols].corr(method='spearman')\n"
            "fig_corr = px.imshow(\n"
            "    corr_matrix, text_auto='.2f', color_continuous_scale='RdBu_r', zmin=-1, zmax=1,\n"
            "    title='Spearman Rank Correlation Heatmap', template='plotly_white'\n"
            ")\n"
            "fig_corr.show()"
        ))
        corr_notes = [
            f"- **`{c['feature_a']}` vs `{c['feature_b']}`**: Spearman $\\rho = {c['spearman_rho']}$ (Pearson $r = {c['pearson_r']}$)"
            for c in profile.get("top_correlations", [])[:3]
        ]
        _ns_txt = r'No statistically significant difference at $\alpha = 0.05$'
        test_notes = [
            f"- **{t['test']} (`{t['grouping_col']}` on `{t['metric_col']}`)**: Statistic = `{t['statistic']}`, $p = {t['p_value']}$ ({'Statistically significant' if t['significant_at_0_05'] else _ns_txt})."
            for t in profile.get("group_tests", [])[:4]
        ]
        cells.append(md_cell(
            "### Insights — Correlation & Statistical Hypothesis Findings\n"
            + ("\n".join(corr_notes + test_notes) if (corr_notes or test_notes) else "- Feature correlations evaluated using rank-order Spearman coefficients.")
        ))

    if profile.get("data_issues"):
        issue_md = "\n".join(f"{idx}. {txt}" for idx, txt in enumerate(profile["data_issues"], 1))
        cells.append(md_cell(f"### Insights — Detected Data Issues for Further Analysis\n{issue_md}"))

    nb_dict["cells"] = cells
    nb_path.parent.mkdir(parents=True, exist_ok=True)
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb_dict, f, indent=1, ensure_ascii=False)

    executed = False
    try:
        res = subprocess.run(
            ["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", str(nb_path.name)],
            cwd=str(nb_path.parent),
            capture_output=True,
            text=True,
            timeout=120,
        )
        executed = (res.returncode == 0)
    except Exception:
        executed = False
    return executed


# ============================================================================
# 7. USER-PERSPECTIVE DYNAMIC GITHUB README.MD GENERATOR
# ============================================================================
def generate_readme(
    dataset_name: str,
    slug: str,
    audit: dict,
    profile: dict,
    chart_files: list[str],
    readme_path: Path,
    project_title: str = "Exploratory Data Analysis Project",
    perspective: str = "End-to-end data cleaning, statistical profiling, and actionable insights",
    task_brief: str = "",
    has_pdf_report: bool = False,
) -> None:
    lines = [
        f"# {project_title}",
        "",
        f"**Dataset Analyzed:** `{dataset_name}`  ",
        f"**Analytical Perspective & Goal:** {perspective}",
        "",
    ]

    if task_brief:
        lines.extend([
            "## 1. Project / Task Scope",
            "",
            task_brief,
            "",
        ])

    sec_num = 2 if task_brief else 1

    # Pre-Analysis Questions Section
    if profile.get("pre_analysis_questions"):
        lines.extend([f"## {sec_num}. Pre-Analysis Meaningful Business Questions", ""])
        for q in profile["pre_analysis_questions"]:
            lines.append(f"{q['id']}. **{q['theme']}:** {q['question']}")
        lines.append("")
        sec_num += 1

    lines.extend([
        f"## {sec_num}. Data Engineering & Cleaning Audit",
        "",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| **Source Dataset** | `{dataset_name}` |",
        f"| **Raw Dimensions** | {audit['raw_shape'][0]:,} rows × {audit['raw_shape'][1]} columns |",
        f"| **Cleaned Dimensions** | {audit['cleaned_shape'][0]:,} rows × {audit['cleaned_shape'][1]} columns |",
        f"| **Duplicates Removed** | {audit['duplicate_rows_removed']:,} |",
        f"| **Dropped Empty/Index Columns** | {', '.join(audit['dropped_empty_or_unnamed_cols']) or 'None'} |",
        f"| **Whitespace / Encoding Fixes** | {audit['cleaned_whitespace_artifacts']:,} cleaned (`{audit.get('encoding_used', 'utf-8')}` -> `utf-8`) |",
        "",
    ])
    sec_num += 1

    lines.extend([f"## {sec_num}. Key Statistical & Hypothesis Findings", ""])
    for col in (profile["analytical_numeric_columns"] or profile["numeric_columns"])[:5]:
        s = profile["numeric_summary"][col]
        driver_txt = ""
        if s.get("outlier_drivers"):
            k_col, k_map = next(iter(s["outlier_drivers"].items()))
            driver_txt = f" — concentrated in `{k_col}`: {k_map}"
        lines.append(
            f"- **`{col}`:** Mean = **{s['mean']:,}**, Median = **{s['median']:,}**, "
            f"IQR = **{s['iqr']:,}** (Min: {s['min']:,}, Max: {s['max']:,}, Skewness: {s['skewness']}, "
            f"IQR Outliers: {s['iqr_outlier_count']}{driver_txt})."
        )

    for c_item in profile.get("top_correlations", [])[:3]:
        lines.append(
            f"- **Correlation (`{c_item['feature_a']}` vs `{c_item['feature_b']}`):** "
            f"Spearman $\\rho = {c_item['spearman_rho']}$ | Pearson $r = {c_item['pearson_r']}$."
        )

    for t_item in profile.get("group_tests", [])[:6]:
        sig = "Statistically significant ($p < 0.05$)" if t_item["significant_at_0_05"] else "Not statistically significant ($p \\ge 0.05$)"
        lines.append(
            f"- **Group Test ({t_item['test']} — `{t_item['grouping_col']}` on `{t_item['metric_col']}`):** "
            f"Statistic = `{t_item['statistic']}`, $p = {t_item['p_value']}$ — {sig}."
        )
    sec_num += 1

    primary_metric = profile.get("primary_metric")
    valid_cats = [c for c in profile["categorical_columns"] if 2 <= profile["categorical_summary"].get(c, {}).get("unique_count", 0) <= 30]
    if primary_metric and valid_cats:
        lines.extend([
            "",
            f"## {sec_num}. Key Business Questions Answered",
            "",
            "| Dimension | Top Driver | Share | Total | Median |",
            "| :--- | :--- | :---: | :---: | :---: |",
        ])
        for cc in valid_cats[:6]:
            cat_info = profile["categorical_summary"][cc]["primary_metric_by_category"]
            if cat_info:
                top_name, top_vals = next(iter(cat_info.items()))
                lines.append(
                    f"| **`{cc}`** | `{top_name}` | {top_vals['share_pct']}% | {top_vals['sum']:,} | {top_vals['median']:,} |"
                )
        sec_num += 1

    if profile.get("data_issues"):
        lines.extend(["", f"## {sec_num}. Detected Data Issues for Further Analysis", ""])
        for idx, issue in enumerate(profile["data_issues"], 1):
            lines.append(f"{idx}. {issue}")
        sec_num += 1

    if chart_files:
        lines.extend(["", f"## {sec_num}. Visual Highlights", ""])
        for cf in chart_files:
            title = cf.replace(".png", "").replace("_", " ").title()
            lines.extend([f"### {title}", f"![{title}](charts/{cf})", ""])
        sec_num += 1

    report_line = "│   ├── EDA_Findings_Report.pdf\n" if has_pdf_report else ""
    lines.extend([
        f"## {sec_num}. Repository Structure",
        "",
        "```text",
        "├── data/",
        f"│   └── cleaned/{slug}_cleaned.csv",
        "├── notebooks/",
        f"│   └── {slug}_eda.ipynb",
        "├── charts/",
        "├── reports/",
        f"{report_line}│   └── eda_summary.json",
        "├── scripts/",
        "│   └── eda_pipeline.py",
        "└── README.md",
        "```",
        "",
        f"## {sec_num + 1}. How to Reproduce Manually",
        "",
        "```bash",
        "pip install pandas numpy scipy matplotlib seaborn plotly nbformat>=4.2.0",
        f"python scripts/eda_pipeline.py --input <path_to_dataset> --out-dir . --project-title \"{project_title}\" --perspective \"{perspective}\"",
        "```",
    ])

    readme_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ============================================================================
# 8. BONUS EXECUTIVE PDF FINDINGS REPORT GENERATOR (CLEAN PAGINATION)
# ============================================================================
def generate_pdf_report(
    dataset_name: str,
    audit: dict,
    profile: dict,
    charts_dir: Path,
    chart_files: list[str],
    pdf_path: Path,
    project_title: str = "Exploratory Data Analysis Report",
    perspective: str = "",
) -> bool:
    try:
        import weasyprint
    except ImportError:
        return False

    primary_metric = profile.get("primary_metric")
    num_cols = profile["analytical_numeric_columns"] or profile["numeric_columns"]
    p_stats = profile["numeric_summary"].get(primary_metric, {}) if primary_metric else {}

    def img_data_uri(fname: str) -> str:
        p = charts_dir / fname
        if not p.exists():
            return ""
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{b64}"

    stat_rows = []
    for c in num_cols[:6]:
        s = profile["numeric_summary"][c]
        driver_lbl = ""
        if s.get("outlier_drivers"):
            _, k_map = next(iter(s["outlier_drivers"].items()))
            top_k = next(iter(k_map.keys()))
            driver_lbl = f" (all {top_k})"
        stat_rows.append(
            f"<tr><td><strong>{html.escape(c)}</strong></td><td>{s['count']:,}</td>"
            f"<td>{s['mean']:,.2f}</td><td>{s['median']:,.2f}</td><td>{s['iqr']:,.2f}</td>"
            f"<td>{s['skewness']:.2f}</td><td>{s['iqr_outlier_count']:,}{html.escape(driver_lbl)}</td></tr>"
        )

    test_rows = []
    for t in profile.get("group_tests", [])[:6]:
        badge = "<span class='badge-sig'>Significant</span>" if t["significant_at_0_05"] else "<span class='badge-ns'>Not significant</span>"
        test_rows.append(
            f"<tr><td>{html.escape(t['test'])}</td><td>{html.escape(t['grouping_col'])} ({t['group_count']} groups)</td>"
            f"<td>{t['statistic']:,.2f}</td><td>{t['p_value']:.4f}</td><td>{badge}</td></tr>"
        )

    issue_items = "".join(
        f"<div class='issue-item'>&#9679; {html.escape(re.sub(r'`', '', iss))}</div>"
        for iss in profile.get("data_issues", [])[:4]
    )

    chart1_html = f"<img src='{img_data_uri(chart_files[0])}' style='width:100%;max-height:210px;object-fit:contain;margin-top:6px;'/>" if len(chart_files) > 0 else ""
    chart4_html = f"<img src='{img_data_uri(chart_files[-1])}' style='width:100%;max-height:220px;object-fit:contain;margin-top:6px;'/>" if len(chart_files) > 1 else ""

    html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
  @page {{
    size: A4;
    margin: 15mm 15mm 16mm 15mm;
    @bottom-center {{
      content: "{html.escape(project_title)}  |  Page " counter(page) " of " counter(pages);
      font-family: 'DejaVu Sans', Arial, sans-serif;
      font-size: 7.5pt;
      color: #64748b;
    }}
  }}
  body {{ font-family: 'DejaVu Sans', Arial, sans-serif; color: #1e293b; font-size: 9.2pt; line-height: 1.42; margin: 0; }}
  .header {{ background: #0f172a; color: #ffffff; padding: 14px 18px; border-radius: 6px; margin-bottom: 12px; }}
  .header h1 {{ margin: 0 0 4px 0; font-size: 14pt; }}
  .header p {{ margin: 0; font-size: 8.5pt; color: #cbd5e1; }}
  .kpi-grid {{ display: table; width: 100%; table-layout: fixed; margin-bottom: 12px; }}
  .kpi-card {{ display: table-cell; background: #f8fafc; border: 1px solid #e2e8f0; border-top: 3px solid #1d4ed8; padding: 9px; text-align: center; }}
  .kpi-val {{ font-size: 12.5pt; font-weight: bold; color: #0f172a; }}
  .kpi-lbl {{ font-size: 7.5pt; color: #64748b; text-transform: uppercase; }}
  h2 {{ font-size: 11pt; color: #0f172a; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 3px; margin-top: 12px; margin-bottom: 6px; }}
  table.data {{ width: 100%; border-collapse: collapse; margin-top: 5px; font-size: 8.3pt; }}
  table.data th {{ background: #1e293b; color: #ffffff; text-align: left; padding: 5px 7px; }}
  table.data td {{ border-bottom: 1px solid #e2e8f0; padding: 4.5px 7px; }}
  .badge-sig {{ background: #dcfce7; color: #166534; padding: 2px 6px; border-radius: 4px; font-weight: bold; font-size: 7.5pt; }}
  .badge-ns {{ background: #f1f5f9; color: #475569; padding: 2px 6px; border-radius: 4px; font-size: 7.5pt; }}
  .issue-box {{ background: #f8fafc; border-left: 3px solid #0f766e; padding: 8px 10px; margin-top: 6px; }}
  .issue-item {{ margin-bottom: 4px; font-size: 8.4pt; }}
</style>
</head>
<body>
  <div class="header">
    <h1>{html.escape(project_title)}</h1>
    <p>Dataset: {html.escape(dataset_name)} &middot; {html.escape(perspective)}</p>
  </div>

  <div class="kpi-grid">
    <div class="kpi-card"><div class="kpi-val">{audit['cleaned_shape'][0]:,}</div><div class="kpi-lbl">Clean Records</div></div>
    <div class="kpi-card"><div class="kpi-val">{audit['cleaned_shape'][1]}</div><div class="kpi-lbl">Clean Features</div></div>
    <div class="kpi-card"><div class="kpi-val">{p_stats.get('median', 0):,.2f}</div><div class="kpi-lbl">Median {html.escape(str(primary_metric or 'Metric'))}</div></div>
    <div class="kpi-card"><div class="kpi-val">{p_stats.get('iqr_outlier_count', 0):,}</div><div class="kpi-lbl">IQR Outliers</div></div>
  </div>

  <h2>1. Data Cleaning Audit &amp; Descriptive Statistics</h2>
  <p style="margin:4px 0;">Raw dataset (<strong>{audit['raw_shape'][0]:,} rows &times; {audit['raw_shape'][1]} columns</strong>, <code>{audit.get('encoding_used', 'utf-8')}</code> encoding) was standardized to <code>snake_case</code>, removing <strong>{audit['duplicate_rows_removed']:,}</strong> duplicate rows and dropping empty columns (<code>{html.escape(', '.join(audit['dropped_empty_or_unnamed_cols']) or 'None')}</code>).</p>
  <table class="data">
    <thead><tr><th>Feature</th><th>Count</th><th>Mean</th><th>Median</th><th>IQR</th><th>Skew</th><th>IQR Outliers</th></tr></thead>
    <tbody>{''.join(stat_rows)}</tbody>
  </table>
  {chart1_html}

  <h2>2. Segment Drivers &amp; Non-Parametric Hypothesis Tests</h2>
  {chart4_html}
  <table class="data">
    <thead><tr><th>Test</th><th>Dimension on {html.escape(str(primary_metric or 'Target'))}</th><th>Statistic</th><th>p-value</th><th>Result (&alpha;=0.05)</th></tr></thead>
    <tbody>{''.join(test_rows) if test_rows else '<tr><td colspan="5">No multi-group hypothesis tests applicable.</td></tr>'}</tbody>
  </table>

  <h2>3. Detected Data Issues &amp; Further Analysis Readiness</h2>
  <div class="issue-box">
    {issue_items if issue_items else '<div class="issue-item">All columns passed schema completeness and numeric consistency checks.</div>'}
  </div>
</body>
</html>
"""
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    weasyprint.HTML(string=html_doc).write_pdf(str(pdf_path))
    return True


# ============================================================================
# 9. CLI ENTRYPOINT
# ============================================================================
def run_pipeline(
    input_path: str,
    out_dir: str,
    project_title: str = "Exploratory Data Analysis Project",
    perspective: str = "End-to-end data cleaning, statistical profiling, and actionable insights",
    task_brief: str = "",
    target_col: str | None = None,
    generate_pdf: bool = True,
) -> dict:
    in_file = Path(input_path)
    out = Path(out_dir)
    slug = to_snake_case(in_file.stem)

    df_raw, encoding_used = load_tabular_data(str(in_file))
    df_clean, audit = audit_and_clean(df_raw)
    audit["encoding_used"] = encoding_used

    cleaned_csv = out / "data" / "cleaned" / f"{slug}_cleaned.csv"
    cleaned_csv.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(cleaned_csv, index=False, encoding="utf-8")

    profile = profile_dataset(df_clean, target_col=target_col)
    charts = generate_static_charts(df_clean, profile, out / "charts")

    nb_path = out / "notebooks" / f"{slug}_eda.ipynb"
    rel_csv = os.path.relpath(cleaned_csv, nb_path.parent).replace("\\", "/")
    nb_executed = build_jupyter_notebook(
        in_file.name,
        rel_csv,
        audit,
        profile,
        nb_path,
        project_title=project_title,
        perspective=perspective,
        task_brief=task_brief,
    )

    pdf_path = out / "reports" / "EDA_Findings_Report.pdf"
    pdf_created = False
    if generate_pdf:
        pdf_created = generate_pdf_report(
            in_file.name,
            audit,
            profile,
            out / "charts",
            charts,
            pdf_path,
            project_title=project_title,
            perspective=perspective,
        )

    readme_path = out / "README.md"
    generate_readme(
        in_file.name,
        slug,
        audit,
        profile,
        charts,
        readme_path,
        project_title=project_title,
        perspective=perspective,
        task_brief=task_brief,
        has_pdf_report=pdf_created,
    )

    report = {
        "project_title": project_title,
        "perspective": perspective,
        "task_brief": task_brief,
        "audit": audit,
        "profile": profile,
        "charts": charts,
        "notebook": str(nb_path),
        "notebook_executed": nb_executed,
        "pdf_report": str(pdf_path) if pdf_created else None,
        "readme": str(readme_path),
    }
    report_path = out / "reports" / "eda_summary.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description="Senior Data Analyst & Engineer Universal EDA Pipeline (v5)")
    parser.add_argument("--input", required=True, help="Path to input CSV/Excel/Parquet/JSON dataset")
    parser.add_argument("--out-dir", default=".", help="Output project directory")
    parser.add_argument("--project-title", default="Exploratory Data Analysis Project", help="Project or internship title")
    parser.add_argument("--perspective", default="End-to-end data cleaning, statistical profiling, and actionable insights", help="User analytical perspective or business goal")
    parser.add_argument("--task-brief", default="", help="Optional task description or pasted task instructions")
    parser.add_argument("--target-col", default=None, help="Optional primary target metric column name")
    parser.add_argument("--no-pdf", action="store_true", help="Disable Bonus PDF report generation")
    args = parser.parse_args()

    res = run_pipeline(
        input_path=args.input,
        out_dir=args.out_dir,
        project_title=args.project_title,
        perspective=args.perspective,
        task_brief=args.task_brief,
        target_col=args.target_col,
        generate_pdf=not args.no_pdf,
    )
    print(json.dumps({
        "status": "success",
        "cleaned_shape": res["audit"]["cleaned_shape"],
        "notebook": res["notebook"],
        "notebook_executed": res["notebook_executed"],
        "pdf_report": res["pdf_report"],
        "readme": res["readme"],
        "charts": res["charts"],
    }, indent=2))


if __name__ == "__main__":
    main()
