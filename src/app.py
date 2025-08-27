# # import streamlit as st
# # from helpers import (
# #     load_properties,
# #     get_property_by_id,
# #     get_property_by_name,
# #     format_property_response,
# #     polish_response,
# #     FAQS,
# #     save_booking
# # )

# # st.set_page_config(page_title="Zorever Real Estate Bot", page_icon="🏠")
# # st.title("🏠 Zorever Real Estate Chatbot")

# # df = load_properties()
# # user_query = st.text_input("Ask me anything about properties, booking, or FAQs:")

# # if user_query:
# #     user_query_lower = user_query.lower()

# #     # Booking intent — handle first
# #     if any(keyword in user_query_lower for keyword in ["book", "visit", "schedule"]):
# #         st.info("You can book a visit by providing your name and phone number.")
# #         with st.form("booking_form"):
# #             name = st.text_input("Your full name")
# #             phone = st.text_input("Phone number")
# #             prop = st.text_input("Property name or listing ID")
# #             submitted = st.form_submit_button("Book Visit")
# #             if submitted:
# #                 result = get_property_by_id(df, prop.upper()) if prop.upper().startswith("P") else get_property_by_name(df, prop)
# #                 property_id = result.iloc[0]['listing_id'] if not result.empty else ""
# #                 property_name = result.iloc[0]['property_name'] if not result.empty else ""
# #                 save_booking(name, phone, property_id, property_name, user_query)
# #                 st.success("✅ Your visit has been booked. Thank you!")

# #     # FAQ fallback
# #     elif matched_faq := next((FAQS[key] for key in FAQS if key in user_query_lower), None):
# #         st.info(matched_faq)

# #     # Property by ID
# #     elif "property" in user_query_lower and "p00" in user_query_lower:
# #         listing_id = user_query_lower.split("property")[1].strip().upper()
# #         result = get_property_by_id(df, listing_id)
# #         if not result.empty:
# #             raw = format_property_response(result.iloc[0])
# #             st.success(polish_response(raw))
# #         else:
# #             st.warning("Sorry, I couldn't find that property.")

# #     # Property by name
# #     elif "details for" in user_query_lower:
# #         name = user_query_lower.split("details for")[1].strip()
# #         result = get_property_by_name(df, name)
# #         if not result.empty:
# #             raw = format_property_response(result.iloc[0])
# #             st.success(polish_response(raw))
# #         else:
# #             st.warning("No matching property found.")

# #     # Location-based search
# #     elif "properties in" in user_query_lower:
# #         location = user_query_lower.split("in")[1].strip()
# #         if "city" in df.columns:
# #             matching = df[df["city"].str.lower().str.contains(location.lower())]
# #             if not matching.empty:
# #                 for _, row in matching.iterrows():
# #                     st.markdown(polish_response(format_property_response(row)))
# #             else:
# #                 st.warning(f"No properties found in {location.title()}.")
# #         else:
# #             st.error("Location filtering isn't available right now.")

# #     # Fallback
# #     else:
# #         st.warning("I'm not sure how to help with that. Try asking about a property or booking a visit.")


# import streamlit as st
# from helpers import (
#     load_properties,
#     get_property_by_id,
#     get_property_by_name,
#     format_property_response,
#     polish_response,
#     FAQS,
#     save_booking
# )

# st.set_page_config(page_title="Zorever Real Estate Bot", page_icon="🏠")
# st.title("🏠 Zorever Real Estate Chatbot")

# df = load_properties()
# user_query = st.text_input("Ask me anything about properties, booking, or FAQs:")

# if user_query:
#     user_query_lower = user_query.lower()

#     # Booking intent — handle first
#     if any(keyword in user_query_lower for keyword in ["book", "visit", "schedule"]):
#         st.info("You can book a visit by providing your name and phone number.")
#         with st.form("booking_form"):
#             name = st.text_input("Your full name")
#             phone = st.text_input("Phone number")
#             prop = st.text_input("Property name or listing ID")
#             submitted = st.form_submit_button("Book Visit")
#             if submitted:
#                 result = get_property_by_id(df, prop.upper()) if prop.upper().startswith("P") else get_property_by_name(df, prop)
#                 property_id = result.iloc[0]['listing_id'] if not result.empty else ""
#                 property_name = result.iloc[0]['property_name'] if not result.empty else ""
#                 save_booking(name, phone, property_id, property_name, user_query)
#                 st.success("✅ Your visit has been booked. Thank you!")

#     # FAQ fallback
#     elif matched_faq := next((FAQS[key] for key in FAQS if key in user_query_lower), None):
#         st.info(matched_faq)

#     # Property by ID
#     elif "property" in user_query_lower and "p00" in user_query_lower:
#         listing_id = user_query_lower.split("property")[1].strip().upper()
#         result = get_property_by_id(df, listing_id)
#         if not result.empty:
#             raw = format_property_response(result.iloc[0])
#             st.success(polish_response(raw))
#         else:
#             st.warning("Sorry, I couldn't find that property.")

#     # Property by name
#     elif "details for" in user_query_lower:
#         name = user_query_lower.split("details for")[1].strip()
#         result = get_property_by_name(df, name)
#         if not result.empty:
#             raw = format_property_response(result.iloc[0])
#             st.success(polish_response(raw))
#         else:
#             st.warning("No matching property found.")

#     # Location-based search
#     elif "properties in" in user_query_lower:
#         location = user_query_lower.split("in")[1].strip()
#         if "city" in df.columns:
#             matching = df[df["city"].str.lower().str.contains(location.lower())]
#             if not matching.empty:
#                 for _, row in matching.iterrows():
#                     st.markdown(polish_response(format_property_response(row)))
#             else:
#                 st.warning(f"No properties found in {location.title()}.")
#         else:
#             st.error("Location filtering isn't available right now.")

#     # Fallback
#     else:
#         st.warning("I'm not sure how to help with that. Try asking about a property or booking a visit.")


import streamlit as st
from helpers import (
    load_properties,
    get_property_by_id,
    get_property_by_name,
    format_property_response,
    polish_response,
    FAQS,
    save_booking
)

st.set_page_config(page_title="Zorever Real Estate Bot", page_icon="🏠")
st.title("🏠 Zorever Real Estate Chatbot")

df = load_properties()
st.write("📊 Columns in dataset:", df.columns.tolist())  # Debug line

user_query = st.text_input("Ask me anything about properties, booking, or FAQs:")

if user_query:
    user_query_lower = user_query.lower()

    # Booking intent — handle first
    if any(keyword in user_query_lower for keyword in ["book", "visit", "schedule"]):
        st.info("You can book a visit by providing your name and phone number.")
        with st.form("booking_form"):
            name = st.text_input("Your full name")
            phone = st.text_input("Phone number")
            prop = st.text_input("Property name or listing ID")
            submitted = st.form_submit_button("Book Visit")
            if submitted:
                result = get_property_by_id(df, prop.upper()) if prop.upper().startswith("P") else get_property_by_name(df, prop)
                if not result.empty:
                    property_id = result.iloc[0]['listing_id']
                    property_name = result.iloc[0]['property_name']
                else:
                    property_id = ""
                    property_name = ""
                save_booking(name, phone, property_id, property_name, user_query)
                st.success("✅ Your visit has been booked. Thank you!")

    # FAQ fallback
    elif matched_faq := next((FAQS[key] for key in FAQS if key in user_query_lower), None):
        st.info(matched_faq)

    # Property by ID
    elif "property" in user_query_lower and "p00" in user_query_lower:
        listing_id = user_query_lower.split("property")[1].strip().upper()
        result = get_property_by_id(df, listing_id)
        if not result.empty:
            raw = format_property_response(result.iloc[0])
            st.success(polish_response(raw))
        else:
            st.warning("Sorry, I couldn't find that property.")

    # Property by name
    elif "details for" in user_query_lower:
        name = user_query_lower.split("details for")[1].strip()
        result = get_property_by_name(df, name)
        if not result.empty:
            raw = format_property_response(result.iloc[0])
            st.success(polish_response(raw))
        else:
            st.warning("No matching property found.")

    # Location-based search
    elif "properties in" in user_query_lower:
        location = user_query_lower.split("in")[1].strip()
        if "city" in df.columns:
            matching = df[df["city"].str.lower().str.contains(location.lower())]
            if not matching.empty:
                for _, row in matching.iterrows():
                    st.markdown(polish_response(format_property_response(row)))
            else:
                st.warning(f"No properties found in {location.title()}.")
        else:
            st.error("Location filtering isn't available right now.")

    # Fallback
    else:
        st.warning("I'm not sure how to help with that. Try asking about a property or booking a visit.")
