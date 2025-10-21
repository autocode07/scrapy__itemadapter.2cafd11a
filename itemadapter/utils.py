from typing import Any


def is_dataclass_instance(obj: Any) -> bool:
    """
    Return True if the given object is a dataclass object, False otherwise.

    This function always returns False in py35. In py36, it returns False
    if the "dataclasses" backport is not available.

    Taken from https://docs.python.org/3/library/dataclasses.html#dataclasses.is_dataclass.
    """
    try:
        import dataclasses
    except ImportError:
        return False
    return dataclasses.is_dataclass(obj) and not isinstance(obj, type)


def is_attrs_instance(obj: Any) -> bool:
    """
    Return True if the given object is a attrs-based object, False otherwise.
    """
    try:
        import attr
    except ImportError:
        return False
    return attr.has(obj) and not isinstance(obj, type)


def is_scrapy_item(obj: Any) -> bool:
    """
    Return True if the given object is a Scrapy item, False otherwise.
    """
    # Check if the object has the characteristics of a Scrapy item
    if not hasattr(obj, '__class__'):
        return False
    
    obj_class = obj.__class__
    
    # Check if it's a dict-like object with Scrapy item characteristics
    if hasattr(obj_class, '__module__'):
        module_name = obj_class.__module__
        class_name = obj_class.__name__
        
        # Check if it's from a scrapy module or has Item in the name
        if module_name and ('scrapy' in module_name.lower() or 'item' in class_name.lower()):
            # Additional check: Scrapy items are dict-like
            if hasattr(obj, 'keys') and hasattr(obj, 'values') and hasattr(obj, '__getitem__'):
                return True
    
    # Check if it has scrapy.Item-like attributes
    if hasattr(obj, 'fields') and hasattr(obj, '__getitem__') and hasattr(obj, '__setitem__'):
        return True
    
    return False


def is_item(obj: Any) -> bool:
    """
    Return True if the given object belongs to one of the supported types, False otherwise.
    """
    return (
        isinstance(obj, dict)
        or is_scrapy_item(obj)
        or is_dataclass_instance(obj)
        or is_attrs_instance(obj)
    )
