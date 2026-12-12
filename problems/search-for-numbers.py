# https://coderun.yandex.ru/problem/search-for-numbers


def search_for_numbers(nums, k):
    seen = set()

    for number in nums:
        if k - number in seen:
            return True
        seen.add(number)

    return False
