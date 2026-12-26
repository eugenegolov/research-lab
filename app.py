import streamlit as st
from model import simulate, STUDIES

st.set_page_config(page_title="Research lab", page_icon="🔬")
st.caption("APPLIED AI    /    FIELD LAB     •     01")
st.title("What changes when we cap rents?")
st.write("Follow 100 renters and their landlords for five years. Compare the same starting households under two rules.")
st.info("Teaching simulation · Invented rules and data. No AI calls or forecasts.")
a,b = st.columns(2)
cap = a.slider("Annual rent cap (%)", 0, 6, 3)
seed = b.number_input("Random seed", 0, 9999, 7)
exits = st.checkbox("Allow owners to withdraw units", True)
base, trial = [simulate(c, seed, exits=exits) for c in (6, cap)]
for col, field, label in zip(st.columns(2), ["incumbents","rentals"], ["Original renters still housed", "Units still for rent"]):
    count = trial[-1][field]
    col.metric(label, count, f"{count-base[-1][field]:+d} vs baseline")
st.caption("Year 5 counts. The baseline raises rent 6% annually. Set the cap to 6% to check both differences are zero.")
rows = [{"Year": x["year"], "Baseline renters": x["incumbents"], "Policy renters": y["incumbents"],
         "Baseline units": x["rentals"], "Policy units": y["rentals"]} for x,y in zip(base,trial)]
st.line_chart(rows, x="Year", y=["Baseline renters","Policy renters"])
with st.expander("Inspect the numbers and assumptions"):
    st.table(rows)
    st.write("Rent starts at $2,000. Budgets grow 2% per year. Owner thresholds grow 4%. Below threshold an owner has a 15% annual chance of withdrawing a unit if allowed. Remaining tenants leave if rent exceeds their budget. No re-entry or new supply.")
    st.markdown("[Real comparison · San Francisco study](https://www.nber.org/papers/w24181)")
st.divider()
st.header("Does a nap help memory?")
q = st.text_input("Search two human-written summaries", "procedural")
matches = [s for s in STUDIES if q.strip().lower() in s[2].lower()]
st.caption(f"{len(matches)} of 2 summaries match. Try ‘nap’, ‘procedural’ or ‘recall’.")
for pmid,title,summary in matches:
    st.markdown(f"**[{title}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/)**")
    st.write(summary)
if not matches:
    st.warning("No literal match. Try another phrase or clear the search.")
