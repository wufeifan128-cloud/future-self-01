"""Letter to Your Future Self: One Crypto Lesson 的参赛程序。

把一封写给未来自己的短笺写入输出文件，无尾换行。规则只要求
UTF-8 文本、1–500 字符、不能全是空白，不要求一句话；因此这里
写一封 4 行的短笺：称呼、具体时刻与代价、教训与现在不同的做法、
收尾。校验覆盖：非空、字符数在 1–500 之间、4 行。
"""

from pathlib import Path

LETTER = (
    "Dear future me,\n"
    "In the winter of 2022, I sold everything at the bottom because a red "
    "candle scared me more than my own plan did — and then I spent a year "
    "watching the market climb back without me.\n"
    "The lesson isn't 'be brave.' It's this: write your exit rule down "
    "before you buy, and never let a 3 a.m. panic rewrite it.\n"
    "Keep this letter somewhere you'll find it at 3 a.m. — Past you"
)


def _check(text: str) -> None:
    # 非空且不能全是空白
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    # 1–500 字符（含换行符）
    if not 1 <= len(text) <= 500:
        raise ValueError("entry must be 1-500 characters")
    # 短笺结构：4 行（称呼、记忆、教训、收尾）
    if len(text.split("\n")) != 4:
        raise ValueError("entry must be a 4-line letter")


def main() -> None:
    _check(LETTER)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
