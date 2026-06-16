from __future__ import annotations

from datetime import datetime
from pathlib import Path
import time

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parents[2]
RESULT_PATH = ROOT_DIR / "data" / "processed" / "data_result.csv"

ASPECTS = ["Voice", "Flow", "Dancing", "General"]
SENTIMENTS = ["Negative", "Positive", "Neutral"]
CANDIDATE_NAMES = {
    "Double2T": {"double2t", "Double2T", "DOUBLE2T", "double2T"},
    "Tez": {"tez", "Tez", "TEZ"},
}
ASPECT_MAP = {
    "Candidate voice": "Voice",
    "Candidate flow": "Flow",
    "Candidate dancing": "Dancing",
    "Candidate general": "General",
}
SENTIMENT_MAP = {
    "negative": "Negative",
    "positive": "Positive",
    "neutral": "Neutral",
}


def empty_summary() -> pd.DataFrame:
    rows = [
        {"Aspect": aspect, "Sentiment": sentiment, "Count": 0}
        for aspect in ASPECTS
        for sentiment in SENTIMENTS
    ]
    return pd.DataFrame(rows)


def summarize_candidate(df: pd.DataFrame, aliases: set[str]) -> pd.DataFrame:
    summary = empty_summary()
    filtered = df[df["Aspect Term"].isin(aliases)]

    for _, row in filtered.iterrows():
        aspect = ASPECT_MAP.get(row["Aspect Category"])
        sentiment = SENTIMENT_MAP.get(str(row["Sentiment Polarity"]).lower())
        if aspect is None or sentiment is None:
            continue
        mask = (summary["Aspect"] == aspect) & (summary["Sentiment"] == sentiment)
        summary.loc[mask, "Count"] += 1

    return summary


def load_results(path: Path) -> pd.DataFrame:
    if not path.exists():
        st.error(f"Cannot find result file: {path}")
        st.stop()
    return pd.read_csv(path)


def render_chart(candidate_summaries: dict[str, pd.DataFrame]) -> None:
    fig, axes = plt.subplots(1, len(candidate_summaries), figsize=(10, 4))
    if len(candidate_summaries) == 1:
        axes = [axes]

    for ax, (candidate, summary) in zip(axes, candidate_summaries.items()):
        sns.barplot(
            data=summary,
            x="Aspect",
            y="Count",
            hue="Sentiment",
            palette="YlGn",
            ax=ax,
        )
        ax.set_title(candidate)
        ax.set_xlabel("")
        ax.set_ylabel("Count")

    plt.tight_layout()
    st.pyplot(fig)


def main() -> None:
    st.set_page_config(page_title="Rap Viet ABSA Dashboard", layout="wide")
    st.title("Rap Viet Aspect-Based Sentiment Analysis")
    st.caption(f"Last update: {datetime.now():%d %B %Y %H:%M:%S}")

    if "sleep_time" not in st.session_state:
        st.session_state.sleep_time = 5
    if "auto_refresh" not in st.session_state:
        st.session_state.auto_refresh = True

    with st.expander("Dashboard settings", expanded=True):
        left, right = st.columns(2)
        with left:
            auto_refresh = st.checkbox("Auto refresh", st.session_state.auto_refresh)
            if auto_refresh:
                st.session_state.sleep_time = st.number_input(
                    "Refresh rate in seconds",
                    min_value=1,
                    value=st.session_state.sleep_time,
                )
        with right:
            st.radio(
                "Time period",
                ["1 hour", "30 minutes", "10 minutes", "5 minutes"],
                horizontal=True,
                key="time_ago",
            )

    results = load_results(RESULT_PATH)
    st.subheader("Streaming Prediction Results")
    st.dataframe(results, use_container_width=True)

    summaries = {
        candidate: summarize_candidate(results, aliases)
        for candidate, aliases in CANDIDATE_NAMES.items()
    }
    render_chart(summaries)

    if auto_refresh:
        time.sleep(st.session_state.sleep_time)
        st.rerun()


if __name__ == "__main__":
    main()
