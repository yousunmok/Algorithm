def solution(lottos, win_nums):
    grade = [6, 6, 5, 4, 3, 2, 1]
    zero_cnt = lottos.count(0)
    cnt = 0
    for num in lottos:
        cnt += (num in win_nums)

    return [grade[cnt + zero_cnt], grade[cnt]]