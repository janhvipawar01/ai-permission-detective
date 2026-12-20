def get_permission_details(permission_id, permission_catalogue):
    """
    Retrieve details of a permission using its ID.
    """

    for permission in permission_catalogue:

        if permission["id"] == permission_id:
            return permission

    return {
        "error": f"Permission '{permission_id}' was not found."
    }
