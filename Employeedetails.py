def get_employee_info(name,id,department,salary):
    """Returns a formatted string containing employee details
    """
    return(
        f"employee Name:{name},\n"
        f"employee_id:{id},\n"
        f"employee_department:{department},\n"
        f"salary:{salary:.2f}"
    )
    
if __name__ == "__main__":
    print(get_employee_info("John Doe","E101","IT",55000))