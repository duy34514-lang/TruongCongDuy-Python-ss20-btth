
import logging


logging.basicConfig(
    filename="arena_tickets.log",
    filemode='w',
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def find_ticket_by_id(tickets, ticket_id):
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            return ticket
    return None


def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Dữ liệu không được để trống.")


def input_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue

            return value

        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Invalid price input while booking ticket"
            )


def input_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value <= 0:
                print("Giá trị phải lớn hơn 0.")
                continue

            return value

        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")


def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(
        f"{'Mã Vé':<8}"
        f"{'Tên Khách Hàng':<25}"
        f"{'Giá Vé':<10}"
        f"{'Chỗ Ngồi':<12}"
        f"{'Trạng Thái'}"
    )

    print("-" * 70)

    for ticket in tickets:
        try:
            seat = ticket["seat"]

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']:<8}"
                f"{ticket['buyer_name']:<25}"
                f"{ticket['price']:<10}"
                f"{seat[0]}-{seat[1]:<10}"
                f"{status}"
            )

        except KeyError as error:
            print(
                "Lỗi: Một vé đang bị thiếu dữ liệu, "
                "vui lòng kiểm tra lại."
            )

            logging.error(
                "Missing key while displaying ticket: %s",
                error
            )

    print("-" * 70)

    logging.info("User viewed ticket list.")


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input_non_empty("Nhập mã vé: ")

    if find_ticket_by_id(tickets, ticket_id):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")

        logging.warning(
            "Duplicate ticket ID entered: %s",
            ticket_id
        )

        return

    buyer_name = input_non_empty(
        "Nhập tên khách hàng: "
    )

    price = input_positive_float(
        "Nhập giá vé: "
    )

    area = input_non_empty(
        "Nhập khu vực ghế: "
    ).upper()

    seat_number = input_positive_int(
        "Nhập số ghế: "
    )

    ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_number)
    }

    tickets.append(ticket)

    print(
        f"Thành công: Đã đặt vé "
        f"{ticket_id} cho khách hàng {buyer_name}."
    )

    logging.info(
        "Booked new ticket %s for %s",
        ticket_id,
        buyer_name
    )


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input_non_empty(
        "Nhập mã vé cần đổi chỗ: "
    )

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if ticket is None:
        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            "Change seat failed - Ticket %s not found",
            ticket_id
        )

        return

    new_area = input_non_empty(
        "Nhập khu vực ghế mới: "
    ).upper()

    new_seat = input_positive_int(
        "Nhập số ghế mới: "
    )

    ticket["seat"] = (
        new_area,
        new_seat
    )

    print(
        f"Thành công: Đã đổi chỗ vé "
        f"{ticket_id} sang "
        f"{new_area}-{new_seat}."
    )

    logging.info(
        "Seat changed for ticket %s to %s-%s",
        ticket_id,
        new_area,
        new_seat
    )


def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")

    ticket_id = input_non_empty(
        "Nhập mã vé cần hủy: "
    )

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if ticket is None:
        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            "Cancel ticket failed - Ticket %s not found",
            ticket_id
        )

        return

    if ticket["status"] == "Cancelled":
        print(
            f"Vé {ticket_id} đã ở trạng thái "
            "Cancelled trước đó."
        )

        return

    ticket["status"] = "Cancelled"

    print(
        f"Thành công: Vé {ticket_id} đã được hủy."
    )

    logging.warning(
        "Ticket %s has been cancelled.",
        ticket_id
    )


def calculate_total_revenue(ticket_list):
    total = 0.0

    for ticket in ticket_list:
        try:
            if ticket["status"] == "Booked":
                total += ticket["price"]

        except KeyError as error:
            logging.error(
                "Missing key while calculating revenue: %s",
                error
            )

            return 0.0

    return total


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")

    try:
        booked_count = 0
        cancelled_count = 0

        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked_count += 1
            elif ticket["status"] == "Cancelled":
                cancelled_count += 1

        revenue = calculate_total_revenue(
            tickets
        )

        print(
            f"Tổng số vé đã đặt: {booked_count}"
        )

        print(
            f"Tổng số vé đã hủy: {cancelled_count}"
        )

        print(
            f"Tổng doanh thu hợp lệ: {revenue}"
        )

        logging.info(
            "Revenue report generated. Total: %s",
            revenue
        )

    except KeyError as error:
        print(
            "Lỗi: Một vé đang bị thiếu dữ liệu doanh thu."
        )

        logging.error(
            "Missing key while calculating revenue: %s",
            error
        )


def display_menu():
    print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
    print("1. Xem danh sách vé đã bán")
    print("2. Đặt vé mới")
    print("3. Đổi chỗ ngồi")
    print("4. Hủy vé")
    print("5. Báo cáo doanh thu")
    print("6. Thoát chương trình")
    print("=" * 42)


def main():
    while True:
        display_menu()

        try:
            choice = int(
                input(
                    "Chọn chức năng (1-6): "
                )
            )

        except ValueError:
            print(
                "Lựa chọn không hợp lệ."
            )
            continue

        if choice == 1:
            display_tickets(ticket_db)

        elif choice == 2:
            book_ticket(ticket_db)

        elif choice == 3:
            change_seat(ticket_db)

        elif choice == 4:
            cancel_ticket(ticket_db)

        elif choice == 5:
            calculate_revenue(ticket_db)

        elif choice == 6:
            print(
                "Cảm ơn bạn đã sử dụng hệ thống "
                "quản lý vé Rikkei Esports."
            )

            logging.info(
                "Ticket management system closed."
            )

            break

        else:
            print(
                "Vui lòng chọn từ 1 đến 6."
            )


if __name__ == "__main__":
    main()
