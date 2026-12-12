import json
from pathlib import Path
import pandas as pd
import streamlit as st
from risk_engine import prioritize
from advisor import advise

st.markdown(
    "**Discover cryptographic risk. "
    "Engineer quantum-ready defenses.**"
)

st.set_page_config(page_title='AegisQuantum AI',layout='wide')
st.title('AegisQuantum AI')
st.caption('Synthetic cryptographic migration research | Not production security')
rows=prioritize()
if not rows:
    st.warning('Run python generate_assets.py first')
    st.stop()
a,b,c=st.columns(3)
a.metric('Assets',len(rows))
b.metric('Quantum-vulnerable',sum(r['status']=='quantum-vulnerable' for r in rows))
c.metric('High priority',sum(r['priority']=='HIGH' for r in rows))
frame=pd.DataFrame(rows)
st.dataframe(frame)
st.bar_chart(frame.set_index('asset')['score'])
st.download_button('Export inventory',frame.to_csv(index=False),'inventory.csv')
for name in ('math','crypto','benchmark','sensitivity'):
    p=Path(f'reports/{name}.json')
    with st.expander(name.title()):
        if p.exists(): st.json(json.loads(p.read_text()))
        else: st.info('Run run_lab.py first')
if st.button('Send minimized synthetic summary to Claude'):
    try: st.write(advise(rows))
    except Exception: st.error('Advisor unavailable; check configuration privately.')

benchmark_path = Path("reports/benchmark.json")

if benchmark_path.exists():
    results = json.loads(
        benchmark_path.read_text()
    )

    timings = pd.DataFrame(
        results["timings"]
    ).T

    st.subheader("Cryptographic Performance")

    st.bar_chart(timings["median_ms"])

    st.caption(
        "Local operation cycles measured in milliseconds. "
        "Not production TLS benchmarks."
    )