def RLE(str_):
    if len(str_) == 0:
        return ''

    ans = ''
    counter = 1

    for i in range(len(str_) - 1):
        if str_[i] == str_[i + 1]:
            counter += 1
        else:
            ans += str_[i] + (str(counter) if counter > 1 else '')
            counter = 1

    ans += str_[-1] + (str(counter) if counter > 1 else '')

    return ans


# Тестирование
print(RLE("AAMMODDAA"))  # Должно вернуть: A2M2O D2A2
print(RLE("ABC"))  # Должно вернуть: ABC
print(RLE("A"))  # Должно вернуть: A
print(RLE(""))  # Должно вернуть: ''
print(RLE("AAAAA"))  # Должно вернуть: A5
print(RLE("AAMMODDAAC"))  # Должно вернуть: A2M2OD2A2C

## ADDITIONAL
def RLE(s):
    if not s:
        return ''

    result = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(s[i - 1] + (str(count) if count > 1 else ''))
            count = 1

    result.append(s[-1] + (str(count) if count > 1 else ''))

    return ''.join(result)


def check(row: list):
    counter = 0
    max_seat = 0
    for seat in row:
        if seat == 0:
            counter += 1
        else:
            if max_seat < counter:
                max_seat = counter

            counter = 0

    if max_seat % 2:
        return max_seat // 2
    else:
        if row[0] == 1 or row[-1] == 1:
            return max_seat // 2 + 1
        else:
            return max_seat
