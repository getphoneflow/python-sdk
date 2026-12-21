from typing import Literal

ListContactsSortDir = Literal["asc", "desc"]

LIST_CONTACTS_SORT_DIR_VALUES: set[ListContactsSortDir] = {
    "asc",
    "desc",
}


def check_list_contacts_sort_dir(value: str) -> ListContactsSortDir:
    if value in LIST_CONTACTS_SORT_DIR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONTACTS_SORT_DIR_VALUES!r}"
    )
