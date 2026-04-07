from src.utils import is_fuzzy_match, extract_domain


def validate_identity(row):
    first_name = str(row.get('first_name', '')).lower()
    last_name = str(row.get('last_name', '')).lower()
    email = str(row.get('email', '')).lower()
    company = str(row.get('company', '')).lower()

    name_parts = email.split('@')[0] if '@' in email else ""
    name_match = (first_name in name_parts) or (last_name in name_parts) or is_fuzzy_match(first_name + last_name, name_parts)

    domain = extract_domain(email)
    company_match = is_fuzzy_match(domain, company)

    if not name_match:
        return "INVALID", "Email does not match name"
    if not company_match:
        return "RECHECK", "Domain does not match company name"

    return "VALID", "Email and domain verified"

# from src.utils import is_fuzzy_match, extract_domain
#
#
# def validate_identity(row):
#     first_name = str(row['first_name']).lower()
#     last_name = str(row['last_name']).lower()
#     email = str(row['email']).lower()
#     company = str(row['company']).lower()
#
#     # 1. Порівняння email та імені
#     name_parts = email.split('@')[0]
#     name_match = (first_name in name_parts) or (last_name in name_parts) or is_fuzzy_match(first_name + last_name,
#                                                                                            name_parts)
#
#     # 2. Порівняння домену та компанії
#     domain = extract_domain(email)
#     company_match = is_fuzzy_match(domain, company)
#
#     if not name_match:
#         return "INVALID", "Email does not match name"
#     if not company_match:
#         return "RECHECK", "Domain does not match company name"
#
#     return "VALID", ""