texts = [
    """Lieber Bruder!
Du wirst hierbey dein Kleid erhalten, Wie hat es dir den auf der Reise gefallen, mich verlangt es zu wissen, ich erwarte mit der ersten Gelegenheit einen Brief von dir, in lang deiner Abwesenheit ist nichts merkwürdiges vorgefallen.
Mein Vater hatt heute einen sehr starken Amtstag gehabt.
bis freitag wird dich unser hofJud Jud Seelig besuchen und mit diesem werde ich dir weitläufiger schreiben, Küsse der lieben Mutter den Großvater und jungfer Tante die Hand in meinem Namen.
Du wirst von uns allen gegrüßet.
und ich bin dein treuer Bruder
Jacob Grimm""",
    """Lieber Bruder!
Du wirst hierbey dein Kleid erhalten, Wie hatt es dir denn auf der Reise gefallen, mich verlanget es zu wissen, ich erwarte mit der ersten Gelegenheit einen Brief von dir, seit deiner Abwesenheit ist nichts merkwürdiges vorgefallen.
Mein Vater hatte heute einen sehr starken Amtstag gehabt, bis Freitag wird dich unser hofjud Jud Seelig besuchen und mit diesem werde ich dir weitläufliger schreiben,
Küße der lieben Mutter dem Großvater und jungfer Tante die Hand in meinem Nammen.
Du wirst von uns allen gegrüßet, und ich bin dein treuer Bruder
Jacob Grimm""",
    """Lieber Bruder!
Du wirst hierbey dein Kleid erhalten, Wie hat es dir den auf der Reise gefalen, mich verlangt es u wissen, ich erwarte mit der ersten Gelegenheit einen Brief von dir, in lang deiner Abwesenheit ist nichts merkwürdiges vorgefallen.
Mein Vater hat heute einen sehr starken Amtstag gehabt.
bis freitag wird dich unser hofJud Jud Seelig besuchen und mit diesem werde ich dir weitläufiger schreiben, Küsse der lieben Mutter den Großvater und jungfer Tante die Hand in meinem Namen.
Du wiest von uns allen gegrüßet.
und ich bin dein treuer Bruder
Jacob Grim""",
]


def needlemanWunsch(
    text1: str, text2: str
) -> tuple[int, list[tuple[str | None, str | None]]]:
    n1 = len(text1)
    n2 = len(text2)

    dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
    for i in range(n1 + 1):
        dp[i][0] = i
    for j in range(n2 + 1):
        dp[0][j] = j

    for i in range(1, n1 + 1):
        for j in range(1, n2 + 1):
            replace = dp[i - 1][j - 1] + (1 if text1[i - 1] != text2[j - 1] else 0)
            remove = dp[i - 1][j] + 1
            insert = dp[i][j - 1] + 1
            dp[i][j] = min(replace, remove, insert)

    # traceback
    alignment = []
    i = n1
    j = n2
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            cost = 1 if text1[i - 1] != text2[j - 1] else 0
            # replaced
            if dp[i][j] == dp[i - 1][j - 1] + cost:
                alignment.append((text1[i - 1], text2[j - 1]))
                i -= 1
                j -= 1
                continue

        if i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            # removed
            alignment.append((text1[i - 1], None))
            i -= 1
        else:
            # added
            alignment.append((None, text2[j - 1]))
            j -= 1

    alignment.reverse()
    return dp[n1][n2], alignment


def printDifferences(
    alignment: list[tuple[str | None, str | None]], contextSize: int = 20
) -> None:
    i = 0
    while i < len(alignment):
        if alignment[i][0] == alignment[i][1]:
            i += 1
            continue

        start = i
        while i < len(alignment) and alignment[i][0] != alignment[i][1]:
            i += 1
        end = i

        leftChange = "".join(left or "" for left, _ in alignment[start:end]) or "ø"
        rightChange = "".join(right or "" for _, right in alignment[start:end]) or "ø"
        contextStart = max(0, start - contextSize)
        contextEnd = min(len(alignment), end + contextSize)
        leftContext = "".join(
            left or "" for left, _ in alignment[contextStart:contextEnd]
        )
        rightContext = "".join(
            right or "" for _, right in alignment[contextStart:contextEnd]
        )

        print(
            f"{{{leftChange!r},{rightChange!r}}} : {leftContext!r} : {rightContext!r}"
        )


if __name__ == "__main__":
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            distance, alignment = needlemanWunsch(texts[i], texts[j])
            print(f"\ntext{i+1} vs text{j+1}, odległość: {distance}")
            printDifferences(alignment)
