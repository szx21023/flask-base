import os
import json

def update_dict_with_cast(curr_conf: dict, new_conf: dict):
    for key in curr_conf.keys():
        if key in new_conf:
            key_type = type(curr_conf[key])
            cast_func = key_type if key_type in (str, int) else json.loads
            curr_conf[key] = cast_func(new_conf[key])

def list_to_dict(lst: list, col: str):
    # ex: lst = [{'name': 'a', 'age': 10}, {'name': 'b', 'age': 5}]
    # function(lst, 'name') => {'a':{'name': 'a', 'age': 10}, 'b':{'name': 'b', 'age': 5}}
    return {item[col]: item for item in lst}

def crontab_to_dict(crontab_str):
    """
    將 crontab 字串轉換為字典格式
    :param crontab_str: crontab 字串
    :return: 字典格式的 crontab
    """
    minute, hour, day_of_week, day_of_month, month_of_year = crontab_str.split(' ')
    return {
        'minute': minute,
        'hour': hour,
        'day_of_week': day_of_week,
        'day_of_month': day_of_month,
        'month_of_year': month_of_year
    }

def str_to_json(text):
    return json.loads(text.replace("'", '"'))

def delete_the_file(file_name):
    """
    刪除檔案
    :param file_name: 檔案名稱
    """
    if os.path.exists(file_name):
        os.remove(file_name)

    else:
        print(f"檔案 {file_name} 不存在，無法刪除。")
