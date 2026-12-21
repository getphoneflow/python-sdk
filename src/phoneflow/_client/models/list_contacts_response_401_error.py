from typing import Literal

ListContactsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_CONTACTS_RESPONSE_401_ERROR_VALUES: set[ListContactsResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_contacts_response_401_error(
    value: str,
) -> ListContactsResponse401Error:
    if value in LIST_CONTACTS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONTACTS_RESPONSE_401_ERROR_VALUES!r}"
    )
