# https://coderun.yandex.ru/problem/the-problem-of-digital-nomad-joe


def solution(folder, callback):
    result = []

    def is_damaged(name):
        shortened = ''
        for char in name:
            if not shortened or shortened[-1] != char:
                shortened += char
        return shortened == 'file' and len(shortened) < len(name)

    def process(item, done):
        if isinstance(item, str):
            if is_damaged(item):
                result.append(item)
            done()
        elif hasattr(item, 'read') and hasattr(item, 'size'):
            def read_next(index, size):
                if index == size:
                    done()
                    return

                item.read(index, lambda child: process(
                    child,
                    lambda: read_next(index + 1, size)
                ))

            item.size(lambda size: read_next(0, size))
        else:
            done()

    process(folder, lambda: callback(sorted(result)))
