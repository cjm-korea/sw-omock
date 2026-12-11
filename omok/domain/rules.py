"""도메인 계층: 외부 프레임워크 의존성이 없는 순수 오목 게임 규칙."""

SIZE = 15       # 판 크기 (15×15)
WIN = 5         # 승리 기준 돌 수
EMPTY = '·'     # 빈 칸
BLACK = '흑'    # 흑돌
WHITE = '백'    # 백돌

DIRECTIONS = [(0, 1), (1, 0), (1, 1), (1, -1)]


# [블록 1] 빈 판 만들기 : SIZE×SIZE 2차원 리스트
def make_board():
    return [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]


# [블록 2] (r, c)가 판 안에 있는가?
def in_board(r, c):
    return 0 <= r < SIZE and 0 <= c < SIZE


# [블록 3] 둘 수 있는 칸인가? : 판 안이고, 비어 있어야 한다
def can_place(board, r, c):
    if not in_board(r, c):
        return False
    return board[r][c] == EMPTY


# [블록 4] (r, c)에서 (dr, dc) 방향으로 같은 돌이 몇 개 이어지나 (시작 칸 제외)
def count_dir(board, r, c, dr, dc):
    stone = board[r][c]
    count = 0
    r += dr
    c += dc
    while in_board(r, c) and board[r][c] == stone:
        count += 1
        r += dr
        c += dc
    return count


# [블록 5] 방금 둔 (r, c)로 이겼는가? : 흑은 정확히 5개, 백은 5개 이상
def is_win(board, r, c):
    stone = board[r][c]
    for dr, dc in DIRECTIONS:
        total = 1 + count_dir(board, r, c, dr, dc) + count_dir(board, r, c, -dr, -dc)
        if stone == BLACK and total == WIN:
            return True
        if stone == WHITE and total >= WIN:
            return True
    return False


# [블록 6] (dr, dc) 줄이 열린 3인가? : 딱 3개가 이어지고 양 끝이 빈 칸
def is_open_three(board, r, c, dr, dc):
    a = count_dir(board, r, c, dr, dc)
    b = count_dir(board, r, c, -dr, -dc)
    if 1 + a + b != 3:
        return False
    r1 = r + (a + 1) * dr
    c1 = c + (a + 1) * dc
    r2 = r - (b + 1) * dr
    c2 = c - (b + 1) * dc
    return can_place(board, r1, c1) and can_place(board, r2, c2)


# [블록 7] 3-3인가? : 열린 3이 두 줄 이상 생기면 금지
def is_double_three(board, r, c):
    count = 0
    for dr, dc in DIRECTIONS:
        if is_open_three(board, r, c, dr, dc):
            count += 1
    return count >= 2


# [블록 8] 판이 꽉 찼는가? (무승부 확인)
def is_full(board):
    for row in board:
        if EMPTY in row:
            return False
    return True


# [블록 9] 다음 차례 : 흑 ↔ 백
def next_turn(stone):
    return WHITE if stone == BLACK else BLACK


# [블록 11] 장목(6개 이상)인가?
def is_overline(board, r, c):
    for dr, dc in DIRECTIONS:
        total = 1 + count_dir(board, r, c, dr, dc) + count_dir(board, r, c, -dr, -dc)
        if total > WIN:
            return True
    return False


# [블록 12] (r, c)가 stone 차례의 금지 자리인가? (심화 A + B 통합)
def is_forbidden(board, r, c, stone):
    if stone == WHITE:
        return False
    if not can_place(board, r, c):
        return False
    board[r][c] = stone
    result = False
    if not is_win(board, r, c):
        result = is_double_three(board, r, c) or is_overline(board, r, c)
    board[r][c] = EMPTY
    return result
