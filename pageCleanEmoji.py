from state import cleanEntityEmoji


def checkEmoji(line, idx):
    for character in line:
        if ord(character) > 127023 or character=='\t':
            cleanEntityEmoji.mErrorIdxList.append(idx)
            return False
    return True
