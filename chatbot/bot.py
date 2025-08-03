def get_response(user_input: str) -> str:
    user_input = user_input.lower()

    if "こんにちは" in user_input:
        return "こんにちは！ご機嫌いかがですか？"
    elif "さようなら" in user_input:
        return "さようなら！またお話しましょう。"
    elif "元気" in user_input:
        return "私は元気です！ありがとう。"
    else:
        return "すみません、よくわかりません。"
