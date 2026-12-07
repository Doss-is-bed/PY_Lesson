from datetime import date, datetime

import streamlit as st

from web.controller import (
    create_person,
    get_reminders,
    list_people,
    remove_person,
    update_person,
)

DATE_FORMAT = "%d.%m.%Y"
MIN_DATE = date(1900, 1, 1)

STYLE = """
<style>
h1, h2, h3 { color: #8E44AD; }
.stButton > button, .stFormSubmitButton > button {
    border-radius: 14px;
    min-height: 3rem;
    font-size: 1.05rem;
}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] {
    background: linear-gradient(90deg, #8E44AD, #E84393);
    border: none;
    color: #FFFFFF;
}
.bd-card {
    background: #FBEFF8;
    border-left: 6px solid #E84393;
    border-radius: 14px;
    padding: 0.8rem 1rem;
    margin-bottom: 0.6rem;
    font-size: 1.1rem;
}
.bd-today { background: #F3E1FA; border-left-color: #8E44AD; }
</style>
"""


def _when(days_left):
    if days_left == 0:
        return "🎉 Today!"
    if days_left == 1:
        return "🔔 Tomorrow"
    return f"🎂 In {days_left} days"


def _to_date(text):
    return datetime.strptime(text, DATE_FORMAT).date()


def _render_reminders():
    st.subheader("Upcoming birthdays")
    reminders = get_reminders()
    if not reminders:
        st.info("No birthdays in the next 10 days")
        return
    for _, person, days_left, age in reminders:
        css = "bd-card bd-today" if days_left == 0 else "bd-card"
        st.markdown(
            f'<div class="{css}"><b>{_when(days_left)}</b> — '
            f"{_escape(person['name'])} (turning {age})</div>",
            unsafe_allow_html=True,
        )


def _escape(text):
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _render_add_form(revision):
    with st.expander("➕ Add person"):
        with st.form("add_form", clear_on_submit=True):
            name = st.text_input("Name")
            birthday = st.date_input(
                "Birthday",
                value=date(2000, 1, 1),
                min_value=MIN_DATE,
                max_value=date.today(),
                format="DD.MM.YYYY",
            )
            nickname = st.text_input("Nickname")
            description = st.text_area("Description")
            submitted = st.form_submit_button("Add", type="primary")
        if submitted:
            try:
                create_person(name, birthday.strftime(DATE_FORMAT), nickname, description)
            except ValueError as error:
                st.error(str(error))
            else:
                st.session_state["revision"] += 1
                st.rerun()


def _render_person(number, person, days_left, age, revision):
    nickname = person.get("nickname", "")
    title = f"{person['name']} — {person['birthday']}"
    with st.container(border=True):
        st.markdown(f"**{_escape(title)}**")
        st.write(f"{_when(days_left)} · turning {age}")
        if nickname:
            st.caption(f"Nickname: {nickname}")
        if person.get("description"):
            st.write(person["description"])

        with st.expander("✏️ Edit"):
            with st.form(f"edit_form_{revision}_{number}"):
                name = st.text_input("Name", value=person["name"])
                birthday = st.date_input(
                    "Birthday",
                    value=_to_date(person["birthday"]),
                    min_value=MIN_DATE,
                    max_value=date.today(),
                    format="DD.MM.YYYY",
                )
                new_nick = st.text_input("Nickname", value=nickname)
                description = st.text_area(
                    "Description", value=person.get("description", "")
                )
                saved = st.form_submit_button("Save", type="primary")
            if saved:
                try:
                    update_person(
                        number, name, birthday.strftime(DATE_FORMAT), new_nick, description
                    )
                except ValueError as error:
                    st.error(str(error))
                except IndexError:
                    st.error("This person no longer exists")
                else:
                    st.session_state["revision"] += 1
                    st.rerun()

        if st.session_state.get("confirm_delete") == number:
            st.warning(f"Delete {person['name']}?")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Yes, delete", key=f"yes_{revision}_{number}", type="primary"):
                    try:
                        remove_person(number)
                    except IndexError:
                        st.error("This person no longer exists")
                    else:
                        st.session_state["confirm_delete"] = None
                        st.session_state["revision"] += 1
                        st.rerun()
            with col2:
                if st.button("Cancel", key=f"no_{revision}_{number}"):
                    st.session_state["confirm_delete"] = None
                    st.rerun()
        elif st.button("🗑️ Delete", key=f"delete_{revision}_{number}"):
            st.session_state["confirm_delete"] = number
            st.rerun()


def render_app():
    st.set_page_config(page_title="Birthdays", page_icon="🎂")
    st.markdown(STYLE, unsafe_allow_html=True)
    st.title("🎂 Birthday Manager")
    if "revision" not in st.session_state:
        st.session_state["revision"] = 0
    revision = st.session_state["revision"]

    _render_reminders()
    _render_add_form(revision)

    st.subheader("Your list")
    query = st.text_input("🔍 Search by name or nickname", key="search")
    people = list_people(query)
    if not people:
        st.info("Nobody found" if query.strip() else "The list is empty")
    for number, person, days_left, age in people:
        _render_person(number, person, days_left, age, revision)
