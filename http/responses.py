def standard_response(data=None, message=''):
    return {
        "data": data,
        "message": message
    }

def pagination_response(data, page_no, page_size, total_page, total_nums, message=''):
    return {
        "data": data,
        "page_no": page_no,
        "page_size": page_size,
        "total_page": total_page,
        "total_nums": total_nums,
        "message": message
    }