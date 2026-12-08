class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None
        self.tail = None
        self.size = 0
        self.limit = limit

    def _detach(self, node):
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None
        self.size -= 1

    def _add_first(self, node):
        node.prev = None
        node.next = self.head

        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node

        self.head = node
        self.size += 1

    def _find(self, code):
        current = self.head
        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == code:
                return current
            current = current.next
        return None

    def record(self, code, title):
        code = code.strip().upper()
        title = title.strip()
        value = f"{code} - {title}"
        node = self._find(code)

        if node is self.head and node is not None:
            return f"Bài {code} đang ở đầu lịch sử."

        if node is not None:
            self._detach(node)
            self._add_first(node)
            return f"Đã đưa lên đầu: {node.value}"

        self._add_first(Node(value))

        if self.size > self.limit:
            oldest_value = self.tail.value
            self._detach(self.tail)
            return f"Đã ghi: {value} (bỏ bài cũ nhất: {oldest_value})"

        return f"Đã ghi: {value}"

    def remove_song(self, code):
        code = code.strip().upper()
        node = self._find(code)

        if node is None:
            return f"Không tìm thấy bài {code} trong lịch sử."

        value = node.value
        self._detach(node)
        return f"Đã xóa khỏi lịch sử: {value}"

    def to_lines(self):
        if self.head is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        current = self.head
        position = 1

        while current is not None:
            lines.append(f"{position}. {current.value}")
            position += 1
            current = current.next

        return lines

    def to_lines_oldest_first(self):
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        current = self.tail
        position = 1

        while current is not None:
            lines.append(f"{position}. {current.value}")
            position += 1
            current = current.prev

        return lines


if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))
    for line in history.to_lines():
        print(line)
    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)
    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))
    for line in history.to_lines():
        print(line)
    print("Bài cũ nhất:", history.tail.value)
