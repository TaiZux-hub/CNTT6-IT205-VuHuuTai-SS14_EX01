'''
1. Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). Theo định nghĩa hàm ban đầu, 
giá trị 15000 đang được gán cho tham số nào? Giá trị 0.1 đang được gán cho tham số nào?
 -> Giá trị 15000 phải được truyền cho tham số shipping_fee - phía gioa hàng, giá trị 0.1 
 được truyền cho discount - tỉ lệ giảm giá.

2. Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch như thế nào khiến kết 
quả in ra là một số âm? (Gợi ý: giải thích phép nhân đang diễn ra).
-> công thức ban đầu là: 
    Tổng tiền = Giá gốc - (Giá gốc * Tỉ lệ giảm giá) + Phí giao hàng
    vậy: 
    Tổng tiền = 100000 - (100000 * 15000) + 0.1
    Tỉ lệ giảm giá và phí giao hàng đặt sai vị trí gây ra sai lệch nghiêm trọng khi giá gốc phải trừ 
    cho chính nó n hân một giá trị 1500 khổng lồ mà chỉ cộng 0,1 gây ra số tiền âm rất lớn 
3. Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError?
-> calculate_final_price không có return trả về giá trị chỉ có print in ra màn hình nên mặc định
    trả về đối tượng rỗng là none khi hàm hết thúc
    cho nên ở total được trả về là none hệ thống tính none + 5000  gây lỗi dữ liệu typeError
    (noneType không thể thực hiện phép tính với int)
4. Biến order_total đang mang giá trị gì? Tại sao nó lại mang giá trị đó?
-> calculate_final_price không có return trả về giá trị chỉ có print in ra màn hình nên mặc định
    trả về đối tượng rỗng là none khi hàm hết thúc
    mà hàm này được gán cho order_total nên biến này mang giá trị none
5. Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là gì?
-> print(total) chỉ thực hiện in ra màn hình kết quả chứ không mang giá trị trả về cho hàm khi đó 
    hàm mang giá trị mặc định là none
    return(total) trà về giá trị total khi hàm kết thúc, giá trị sẽ mang kiểu dữ liệu được quy định trong hàm 
    giá trị đó có thể sử dụng để lm các công việc tính toán trong logic bài toán
6. Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính 
xác thay vì gây lỗi?
-> Truyền đúng giá trị theo tham số giá gốc là 100000 giảm giá 0.1 và ship 1500, ngoài ra thêm return 
    trả về giá trị total để tính toán final_payment
'''



# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    # print("Đã tính xong tổng tiền:", total)
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)