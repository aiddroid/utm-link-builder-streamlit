from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
import streamlit as st

st.set_page_config(page_title="UTM Link Builder", page_icon="🔗")
st.title("🔗 UTM Link Builder")
st.write("Build a campaign URL by adding UTM parameters to any website link.")

base = st.text_input("Website URL", placeholder="https://example.com/page")
source = st.text_input("Campaign source (utm_source)", value="streamlit")
medium = st.text_input("Campaign medium (utm_medium)", placeholder="e.g. social")
campaign = st.text_input("Campaign name (utm_campaign)", placeholder="e.g. launch")
term = st.text_input("Campaign term (utm_term)", help="Optional")
content = st.text_input("Campaign content (utm_content)", help="Optional")

try: parts = urlsplit(base.strip())
except ValueError: parts = urlsplit("")
valid = parts.scheme in ("http", "https") and bool(parts.netloc) and not any(c.isspace() for c in parts.netloc)
params = {"utm_source": source.strip(), "utm_medium": medium.strip(), "utm_campaign": campaign.strip(), "utm_term": term.strip(), "utm_content": content.strip()}
query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k not in params or not params[k]] + [(k, v) for k, v in params.items() if v]
result = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))
if base and not valid: st.warning("Enter a complete URL starting with http:// or https://.")
if valid: st.subheader("Your final link")
if valid: st.code(result, language=None)
if valid: st.link_button("Open generated link", result)

st.divider()
st.subheader("Project examples")
st.write("Explore these projects with Streamlit as the source.")
st.link_button("Saltline Games", "https://saltline.games/?utm_source=streamlit")
st.link_button("Kawaiemoji", "https://kawaiemoji.com/en?utm_source=streamlit")
st.link_button("ViGen", "https://vigen.app/?utm_source=streamlit")

st.link_button("Play Block Breakers", "https://playblockbreakers.com/?utm_source=streamlit")
