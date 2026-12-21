from typing import Literal

ListContactsSortBy = Literal[
    "callCount", "firstCallAt", "latestCallAt", "totalDurationMs"
]

LIST_CONTACTS_SORT_BY_VALUES: set[ListContactsSortBy] = {
    "callCount",
    "firstCallAt",
    "latestCallAt",
    "totalDurationMs",
}


def check_list_contacts_sort_by(value: str) -> ListContactsSortBy:
    if value in LIST_CONTACTS_SORT_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONTACTS_SORT_BY_VALUES!r}"
    )
