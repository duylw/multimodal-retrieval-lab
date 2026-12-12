"""Streamlit demo for the two selected English food-image retrieval methods."""
from __future__ import annotations

import csv
from pathlib import Path

import streamlit as st

from src.bm25_search import expand_query, search_bm25_captions, tokenize

ROOT = Path(__file__).resolve().parent
TOP_K = 5

st.set_page_config(
    page_title="Food Finder · Image Search",
    page_icon="🍜",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .block-container {max-width: 1480px; padding-top: 2rem; padding-bottom: 3rem;}
    .hero {padding: 1.7rem 2rem; border-radius: 22px; margin-bottom: 1rem;
           background: linear-gradient(120deg, #edf5eb 0%, #f8f2e6 100%);}
    .hero-kicker {font-size: .76rem; font-weight: 700; letter-spacing: .11em;
                  text-transform: uppercase; color: #47734f; margin-bottom: .55rem;}
    .hero h1 {font-size: 2.25rem; line-height: 1.15; margin: 0; color: #17271c;}
    .hero p {font-size: 1.02rem; color: #506256; margin: .6rem 0 0 0;}
    .method-copy {min-height: 3.3rem; color: #66736a; font-size: .9rem;}
    .rank-tag {font-size: .77rem; font-weight: 700; color: #47734f; letter-spacing: .04em;}
    div[data-testid="stForm"] {border: 1px solid #e4e9e3; border-radius: 18px; padding: 1.1rem 1.25rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def read_rows(path: str) -> list[dict[str, str]]:
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


metadata_rows = read_rows(str(ROOT / "data/metadata.csv"))
query_rows = read_rows(str(ROOT / "data/queries.csv"))
model_rows = read_rows(str(ROOT / "results/caption_model_full.csv"))

metadata = {row["image_id"]: row for row in metadata_rows}
florence_captions = {row["image_id"]: row["florence_caption"] for row in model_rows}
queries_by_id = {row["query_id"]: row for row in query_rows}

st.markdown(
    f"""
    <div class="hero">
      <div class="hero-kicker">Food &amp; drink image retrieval · {len(metadata)} images</div>
      <h1>Find it from a description</h1>
      <p>Describe a dish or drink in English. Compare Florence-2 caption search with synonym expansion against direct image-text search.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

overview = st.columns(3)
overview[0].metric("Images", len(metadata))
overview[1].metric("Example queries", len(query_rows))
overview[2].metric("Search methods", 2)

st.markdown("#### Try a query")


def load_example() -> None:
    query_id = st.session_state.get("sample_query_id")
    st.session_state.pop("retrieval_results", None)
    st.session_state.pop("searched_query", None)
    st.session_state.pop("siglip_error", None)
    st.session_state["search_query"] = queries_by_id.get(query_id, {}).get("query_text", "")


example_options = ["Choose an example…", *queries_by_id]
st.selectbox(
    "Example descriptions",
    example_options,
    format_func=lambda value: (
        "Choose an example…" if value == "Choose an example…"
        else f"{value} · {queries_by_id[value]['query_text']}"
    ),
    key="sample_query_id",
    on_change=load_example,
    label_visibility="collapsed",
)

with st.form("search_form"):
    query = st.text_input(
        "Describe the food or drink",
        key="search_query",
        placeholder="e.g. a hot bowl of beef pho with fresh herbs",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button("Search images", type="primary", use_container_width=True)

if submitted:
    if not query.strip():
        st.session_state.pop("retrieval_results", None)
        st.session_state.pop("siglip_error", None)
        st.warning("Enter a short English description to start searching.")
    else:
        results = {
            "bm25_florence_synonyms": search_bm25_captions(
                query, florence_captions, TOP_K, expand_synonyms=True
            ),
        }
        try:
            from src.siglip2_search import search_siglip2

            results["siglip2"] = [
                (image_id, score, "") for image_id, score in search_siglip2(query, TOP_K)
            ]
            st.session_state.pop("siglip_error", None)
        except Exception as exc:
            results["siglip2"] = []
            st.session_state["siglip_error"] = str(exc)
        st.session_state["retrieval_results"] = results
        st.session_state["searched_query"] = query.strip()

if st.session_state.get("siglip_error"):
    st.error(f"SigLIP 2 could not run: {st.session_state['siglip_error']}")


def show_method(column, title: str, description: str, results, *, score_label: str, show_caption: bool) -> None:
    with column:
        st.markdown(f"### {title}")
        st.markdown(f'<div class="method-copy">{description}</div>', unsafe_allow_html=True)
        st.divider()
        if not results:
            st.info("No matching images for this query.")
            return
        for rank, (image_id, score, caption) in enumerate(results, 1):
            row = metadata.get(image_id, {})
            image_path = ROOT / row["filename"] if row.get("filename") else None
            with st.container(border=True):
                st.markdown(f'<div class="rank-tag">RANK {rank:02d} · IMAGE {image_id}</div>', unsafe_allow_html=True)
                if image_path and image_path.is_file():
                    st.image(str(image_path), use_container_width=True)
                st.markdown(f"**{row.get('dish_name_en') or 'Food or drink'}**")
                st.caption(f"{score_label}: {score:.3f}")
                with st.expander("Caption details" if show_caption else "How this result was matched"):
                    if show_caption:
                        st.write(caption or "No caption available.")
                    else:
                        st.write("SigLIP 2 compares the English query directly with the image. It does not use a caption for ranking.")


search_results = st.session_state.get("retrieval_results")
searched_query = st.session_state.get("searched_query")
if search_results and searched_query:
    st.divider()
    st.markdown(f"### Results for _{searched_query}_")
    st.caption("Compare the image order. BM25 and cosine scores use different scales, so their numbers are not directly comparable.")

    with st.expander("What each method does"):
        st.markdown(
            "- **Florence-2 + BM25:** Florence captions are generated from the images; BM25 ranks them against your query after adding common English paraphrases.\n"
            "- **SigLIP 2:** compares the query directly with image embeddings, without captions."
        )
        st.caption("The synonym map helps with alternate wording; it does not make BM25 understand negation such as ‘without meat’.")
        original_terms = set(tokenize(searched_query))
        added_terms = sorted(set(expand_query(searched_query)) - original_terms)
        if added_terms:
            st.caption("Florence query additions: " + ", ".join(term.replace("_", " ") for term in added_terms))

    c1, c2 = st.columns(2, gap="large")
    show_method(
        c1, "Florence-2 captions · BM25 + synonyms",
        "Generate English captions once, expand query wording, then rank by lexical match.",
        search_results["bm25_florence_synonyms"], score_label="BM25", show_caption=True,
    )
    show_method(
        c2, "SigLIP 2 · Direct image search",
        "Matches the query to image meaning without an intermediate caption.",
        search_results["siglip2"], score_label="Cosine", show_caption=False,
    )

st.divider()
st.caption(f"English food and drink retrieval · {len(metadata)} images · {len(query_rows)} example queries")
