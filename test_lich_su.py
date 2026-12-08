from lich_su import RecentHistory


def make(limit=4):
    history = RecentHistory(limit)
    history.record("ZM001", "Bình minh trên phố")
    history.record("ZM002", "Mưa đêm")
    history.record("ZM003", "Đường về nhà")
    return history


def check_links(history):
    forward, current = [], history.head
    while current is not None:
        forward.append(current)
        current = current.next
    backward, current = [], history.tail
    while current is not None:
        backward.append(current)
        current = current.prev
    assert forward == backward[::-1]
    assert len(forward) == history.size
    if forward:
        assert history.head.prev is None and history.tail.next is None


def test_ghi_va_hien_thi():
    history = RecentHistory()
    assert history.to_lines() == ["Chưa có lịch sử nghe."]
    assert history.to_lines_oldest_first() == ["Chưa có lịch sử nghe."]
    assert history.record("ZM001", "Bình minh trên phố") == "Đã ghi: ZM001 - Bình minh trên phố"
    assert history.record("ZM002", "Mưa đêm") == "Đã ghi: ZM002 - Mưa đêm"
    assert history.to_lines() == ["1. ZM002 - Mưa đêm", "2. ZM001 - Bình minh trên phố"]
    assert history.to_lines_oldest_first() == ["1. ZM001 - Bình minh trên phố", "2. ZM002 - Mưa đêm"]
    check_links(history)


def test_bay_1_chuan_hoa_du_lieu_nhap():
    history = RecentHistory()
    assert history.record("  zm002 ", " Mưa đêm ") == "Đã ghi: ZM002 - Mưa đêm"


def test_bay_2_nghe_lai_bai_cu():
    history = make()
    assert history.record("zm001", "Bình minh trên phố") == "Đã đưa lên đầu: ZM001 - Bình minh trên phố"
    assert history.size == 3
    assert history.to_lines() == ["1. ZM001 - Bình minh trên phố", "2. ZM003 - Đường về nhà", "3. ZM002 - Mưa đêm"]
    assert history.tail.value == "ZM002 - Mưa đêm"
    check_links(history)


def test_bay_2_nghe_lai_bai_o_giua():
    history = make()
    assert history.record("ZM002", "Mưa đêm") == "Đã đưa lên đầu: ZM002 - Mưa đêm"
    assert history.to_lines_oldest_first() == ["1. ZM001 - Bình minh trên phố", "2. ZM003 - Đường về nhà", "3. ZM002 - Mưa đêm"]
    check_links(history)


def test_bay_3_nghe_lai_bai_dang_o_dau():
    history = make()
    assert history.record("ZM003", "Đường về nhà") == "Bài ZM003 đang ở đầu lịch sử."
    assert history.size == 3
    check_links(history)


def test_bay_4_vuot_gioi_han():
    history = make(limit=3)
    assert history.record("ZM004", "Phố cũ") == "Đã ghi: ZM004 - Phố cũ (bỏ bài cũ nhất: ZM001 - Bình minh trên phố)"
    assert history.size == 3
    assert history.to_lines() == ["1. ZM004 - Phố cũ", "2. ZM003 - Đường về nhà", "3. ZM002 - Mưa đêm"]
    assert history.tail.value == "ZM002 - Mưa đêm"
    check_links(history)


def test_xoa_bai_giua_va_khong_tim_thay():
    history = make()
    assert history.remove_song("ZM999") == "Không tìm thấy bài ZM999 trong lịch sử."
    assert history.remove_song(" zm002 ") == "Đã xóa khỏi lịch sử: ZM002 - Mưa đêm"
    assert history.to_lines() == ["1. ZM003 - Đường về nhà", "2. ZM001 - Bình minh trên phố"]
    check_links(history)


def test_bay_5_xoa_bai_dau_bai_cuoi_va_bai_duy_nhat():
    history = make()
    assert history.remove_song("ZM003") == "Đã xóa khỏi lịch sử: ZM003 - Đường về nhà"
    assert history.head.value == "ZM002 - Mưa đêm"
    check_links(history)
    assert history.remove_song("ZM001") == "Đã xóa khỏi lịch sử: ZM001 - Bình minh trên phố"
    assert history.head is history.tail
    check_links(history)
    history.remove_song("ZM002")
    assert history.head is None and history.tail is None and history.size == 0
    assert history.record("ZM004", "Phố cũ") == "Đã ghi: ZM004 - Phố cũ"
    check_links(history)
