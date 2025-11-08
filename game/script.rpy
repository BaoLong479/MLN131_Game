# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.


default persistent.chapter_1_unlocked = False
default persistent.chapter_2_unlocked = False
default persistent.chapter_3_unlocked = False
default persistent.chapter_4_unlocked = False

default feudal_choice1_a = False
default feudal_choice1_b = False

default feudal_choice2_a = False 
default feudal_choice2_b = False

default feudal_choice3_a = False
default feudal_choice3_b = False

default capitalism_phase_1a = False
default capitalism_phase_1b = False
default capitalism_phase_1c = False

default capitalism_phase_2a = False
default capitalism_phase_2b = False
default capitalism_phase_2c = False

default capitalism_phase_3a = False
default capitalism_phase_3b = False
default capitalism_phase_3c = False

image bg cave_room = im.Scale("cave_room.png", 1920, 1080)
image bg song_nile = im.Scale("song_nile.png", 1920, 1080)
image bg throne_room = im.Scale("throne_room.png", 1920, 1080)
image bg cung_dien = im.Scale("cung_dien.png", 1920, 1080)
image bg ben_cang = im.Scale("ben_cang.png", 1920, 1080)
image bg vuon_hoa = im.Scale("vuon_hoa.png", 1920, 1080)
image bg van_phong = im.Scale("van_phong.png", 1920, 1080)
image bg bieu_tinh = im.Scale("bieu_tinh.png", 1920, 1080)
image bg revolution = im.Scale("revolution.png", 1920, 1080)
image bg riots = im.Scale("riots.png", 1920, 1080)
image bg palace_dark = im.Scale("palace_dark.png", 1920, 1080)
image bg war = im.Scale("war.png", 1920, 1080)
image mc nguyen_thuy = im.Scale("mc nguyen_thuy.png", 900, 1200)
image overseer angry = im.Scale("overseer angry.png", 900, 1200)
image mc chu_no = im.Scale("mc chu_no.png", 900, 1200)
image mc hoang_thuong = im.Scale("mc hoang_thuong.png", 700, 1000)
image thua_tuong delight = im.Scale("thua_tuong delight.png", 800, 1100)
image thua_tuong displease = im.Scale("thua_tuong displease.png", 800, 1100)
image thai_su delight = im.Scale("thai_su delight.png", 850, 1100)
image thai_su displease = im.Scale("thai_su displease.png", 850, 1100)
image khoa_hoc delight = im.Scale("khoa_hoc delight.png", 900, 1200)
image khoa_hoc displease = im.Scale("khoa_hoc displease.png", 900, 1200)
image robot neutral = im.Scale("robot neutral.png", 900, 1200)
image thu_ky neutral = im.Scale("thu_ky neutral.png", 900, 1200)
image thu_ky with_gun = im.Scale("thu_ky with_gun.png", 900, 1200)
image tai_chinh panic = im.Scale("tai_chinh panic.png", 900, 1200)
image mc thu_tuong = im.Scale("mc thu_tuong.png", 800, 1100)
image mc cong_san = im.Scale("mc cong_san.png", 800, 1100)
image mc phat_xit = im.Scale("mc phat_xit.png", 800, 1100)

# The game starts here.

label start:
    "Hãy chơi đến hết một chương để mở khóa chương đó."
    jump nguyen_thuy_age

label nguyen_thuy_age:
    #Narration
    "Chương 1"
    "Khi loài người biết chia sẻ"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg cave_room
    with fade
    play music "audio/ice_age_flute.mp3" fadein 1.0 volume 0.5


    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show mc nguyen_thuy

    # These display lines of dialogue.

    "Tù trưởng" "Hú hú khẹc khẹc..."
    "Tù trưởng" "(Tôi là tù trưởng của bộ lạc Cro-Magnon.)"
    "Tù trưởng" "(Tôi đang có một chút thịt săn được từ đợt săn trước còn sót lại.)"
    "Tù trưởng" "(Tôi đang không biết phải làm gì tiếp theo nữa.)"
    "Tù trưởng" "(Bạn có thể giúp tôi không?)"
    "Tù trưởng" "Hú hú khẹc khẹc..."

    menu:
        "Mọi người nên được chia đều thịt săn được.":
            hide mc nguyen_thuy
            "Xã hội trong đàn trở nên gắn bó và hùng mạnh hơn."
            "Ending 1: Xã hội giản đơn, vô lo nghĩ."
            $ persistent.chapter_1_unlocked = True
            $ renpy.save_persistent()
            return
        "Người mạnh nhất nên được nhiều nhất!":
            hide mc nguyen_thuy
            "Bắt đầu có sự tranh chấp, đấu đá, tiêu diệt lẫn nhau."
            $ persistent.chapter_1_unlocked = True
            $ renpy.save_persistent()
            jump next_stage

label next_stage:
    scene black with fade
    "Thời gian trôi đi... xã hội bắt đầu xuất hiện những kẻ thống trị bằng chế độ nô lệ và những người bị lệ thuộc."
    jump no_le_age

label no_le_age:
    stop music fadeout 1.0
    "Chương 2"
    "Quyền lực và máu"
    scene bg song_nile
    with fade    
    play music "audio/the_nile_river.mp3" fadein 1.0 volume 0.5

    show overseer angry
    "Người giám sát" "Mày làm chả được cái tích sự gì hết!"
    "Người giám sát" "Bọn tao cho mày ăn mà mày chỉ làm được đến thế thôi à!?"
    "Nông Nô" "Làm ơn đi bà ơi...!"
    "Nông Nô" "Chỉ một nắm cơm thì con không có sức để làm thêm đâu..."
    
    "Chủ nông trường" "Có chuyện gì mà ồn ào quá vậy?"
    show overseer angry at left with moveoutleft
    show mc chu_no at right with moveinright
    "Người giám sát" "Dạ thưa ông chủ. Cái thằng này nó chỉ biết ăn mà không biết làm việc."
    "Người giám sát" "Con muốn dạy cho nó một bài học thích đáng!"
    "Chủ nông trường" "Bình tĩnh."
    "Chủ nông trường" "Hãy để ta suy nghĩ một lát đã..."
    hide overseer angry with moveoutleft
    show mc chu_no at center with moveinright

    menu:
        "Tăng cường trừng phạt các nô lệ. Phải dạy cho chúng một bài học!":
            "Chủ nông trường" "Quất nó cho đến khi nó chịu quay lại làm cho ta."
            hide mc chu_no with moveoutright
            show overseer angry with moveinleft
            "Người giám sát" "Rất sẵn lòng, thưa ông chủ!"
            play sound "audio/whip_sound_effect.mp3" volume 0.5
            "Tiếng quất roi xé rách da thịt vang vọng khắp nơi."
            $ persistent.chapter_2_unlocked = True
            $ renpy.save_persistent()
            jump next_stage_2
        "Cho phép các nô lệ có một ngày nghỉ và một phần thưởng nhỏ":
            "Chủ nông trường" "Thôi được. Nếu ngươi ráng làm thêm một chút nữa, ta sẽ thưởng gấp đôi."
            "Nông nô" "Thật sao?! Con đội ơn ông!"
            "Những nô lệ được thưởng ngày càng lệ thuộc vào chủ nô, họ bắt đầu thấy thoải mái với số phận hiện tại."
            "Ending 2: Mãi mãi là nô lệ."
            $ persistent.chapter_2_unlocked = True
            $ renpy.save_persistent()
            return

label next_stage_2:
    scene black with fade
    "Sau khi bị áp bức đến cùng cực, các nô lệ đứng lên nổi dậy, và một thời đại mới bắt đầu."    
    jump phong_kien_age

label phong_kien_age:
    stop music fadeout 1.0
    "Chương 3"
    "Trò chơi vương quyền"
    scene bg throne_room
    with fade
    play music "audio/qing_dynasty.mp3" fadein 1.0 volume 0.5
    show thua_tuong delight with fade
    "Thừa tướng" "Muôn tâu bệ hạ, phương nam sau khi trải qua nạn hạn hán năm ngoái đã khôi phục sản xuất nhưng thuế nộp lên vẫn chưa đủ, công nhiên chống đối, nên phạt."
    show thua_tuong delight at left with moveoutleft
    show thai_su delight with fade
    "Thái Sư" "Muôn tâu bệ hạ, nếu bệ hạ muốn yên dân, nên khoan giảm thuế, khuyến khích buôn bán. Thiên hạ an thì triều đình tự vững."
    hide thua_tuong delight
    hide thai_su delight
    "(Tại sao các khanh cứ đeo ria mép giả hoài vậy?)"

    show thua_tuong delight at left
    show thai_su delight
    show thai_su delight at right with moveoutright
    show mc hoang_thuong
    "Hoàng Đế" "(Một bên thì nói đánh, một bên thì nói thương...)"
    "Hoàng Đế" "(Nếu ta chọn sai, thì e rằng thiên hạ sẽ loạn.)"
    "Hoàng Đế" "(Ta phải làm gì đây...)"
    hide thua_tuong delight
    hide thai_su delight

    menu:
        "Sai quân trấn áp giám sát quan lại nộp thuế đầy đủ":
            $ feudal_choice1_a = True
            "Hoàng Đế" "Truyền chỉ! Ai dám coi thường Thiên mệnh, tru di tam tộc!"
            show thua_tuong delight at left
            "Thừa tướng" "Thánh chỉ đã ban! Quân sĩ sẽ làm rung chuyển bốn phương!"
            show thai_su displease at right
            "Thái Sư" "Bệ hạ, sắt máu không giữ được lòng dân mãi đâu..."
            jump feudal_choice2

        "Hòa hoãn, giảm thuế, củng cố lòng dân":
            $ feudal_choice1_b = True
            "Hoàng Đế" "Hãy truyền chỉ tha thuế ba năm, để dân có cơm ăn áo mặc."
            show thua_tuong displease at left
            "Thừa tướng" "Nhưng bệ hạ! Kho tàng triều đình sẽ vơi đi, bệ hạ!"
            "Hoàng Đế" "Nếu lòng dân tan, giữ vàng bạc cũng vô ích."
            jump feudal_choice2

label feudal_choice2: 
    scene black with fade
    "Một thời gian sau..."
    scene bg throne_room with fade
    "Thương nhân" "Bẩm bệ hạ. Thần từ vùng duyên hải đến, xin tâu bệ hạ: thương nhân ngoại quốc muốn đến triều cống, trao đổi hàng hóa quý hiếm, giao lưu văn hóa kĩ thuật."
    show thua_tuong displease
    "Thừa tướng" "Không thể! Mở cửa là khiến dị giáo, tà vật vào nước!"
    show thua_tuong displease at left with moveoutleft
    show thai_su delight
    "Thái Sư" "Thưa bệ hạ, học hỏi thiên hạ là mở rộng tầm nhìn. Nếu đóng cửa mãi, e rằng nước ta sẽ lạc hậu."
    show thai_su delight at right with moveoutright

    show mc hoang_thuong
    "Hoàng Đế" "(Thiên hạ rộng lớn... liệu ta nên mở cửa đón gió mới, hay khép kín để giữ mình?)"
    "Hoàng Đế" "(Thực sự khiến ta đau đầu...)"
    hide thua_tuong displease
    hide thai_su delight    

    menu:
        "Mở cửa giao thương, học hỏi bên ngoài":
            $ feudal_choice2_a = True
            "Hoàng Đế" "Trẫm cho phép các thuyền buôn nước ngoài đến cảng phía Đông. Lập tiết độ sứ, tránh gian thương."
            show thai_su delight at right
            "Thái Sư" "Bệ hạ quả thật nhìn xa trông rộng!"
            show thua_tuong displease at left
            "Thừa tướng" "Kẻ sĩ mất đạo, dân tâm dễ loạn..."
            "Hoàng Đế" "Ngoài ra, hai khanh có thể thôi mang ria mép giả được không?"
            jump feudal_choice3

        "Đóng cửa, bảo vệ quốc thể":
            $ feudal_choice2_b = True
            "Hoàng Đế" "Trẫm e rằng dị giáo sẽ làm đục nước nhà. Truyền chỉ: hải cấm ba năm!"
            show thua_tuong delight at left
            "Thừa tướng" "Bệ hạ anh minh, anh minh!"
            show thai_su displease at right
            "Thái Sư" "Chúng ta rồi sẽ bỏ lỡ cơ hội đổi mới..."
            jump feudal_choice3

label feudal_choice3:
    scene black with fade
    "Một thời gian sau..."
    scene bg throne_room with fade
    "Tu sĩ" "Thưa bệ hạ, dân lòng bất ổn. Xin bệ hạ hãy cho xây thêm chùa lớn để cầu quốc thái dân an."
    show thai_su displease
    "Thái Sư" "Ngân khố đang cạn, bệ hạ. Xin hãy dùng tiền ấy mở trường, dạy chữ cho dân, gây dựng hiền tài."
    show thai_su displease at right with moveoutright

    show mc hoang_thuong    
    "Hoàng Đế" "(Một bên là đạo lý an dân, một bên là tri thức khai dân trí...)"
    "Hoàng Đế" "(Cả hai đều rất có lý...)"
    hide thai_su displease
    
    menu:
        "Ủng hộ xây chùa, củng cố đức tin":
            $ feudal_choice3_a = True
            "Hoàng Đế" "Trẫm thuận ý. Xây chùa để lòng dân yên, nước mới thịnh."
            "Tu sĩ" "Phật pháp vô biên, phổ độ quốc gia!"
            show thai_su displease at right
            "Thái Sư" "Nhưng rồi dân chỉ biết quỳ lạy, không biết sáng tạo..."
            jump feudal_conclusion

        "Lập Quốc học viện, trọng dụng trí thức":
            $ feudal_choice3_b = True
            "Hoàng Đế" "Trẫm truyền lập Quốc học viện ở kinh thành. Người người phải học lễ, nghĩa, và khoa học."
            show thai_su delight at right
            "Thái Sư" "Thiên tử anh minh! Dân trí khai, nước tất cường!"
            "Tu sĩ" "Nhưng tâm linh rồi sẽ nguội lạnh, thưa bệ hạ..."
            "Hoàng Đế" "Còn khanh nữa! Sao cứ mang ria mép giả hoài vậy?!"
            "Thái Sư" "Do thần thích có ria mép, thưa bệ hạ :>."
            jump feudal_conclusion

label feudal_conclusion:
    if feudal_choice1_b is True and feudal_choice2_a is True and feudal_choice3_b is True:
        stop music fadeout 1.0
        scene bg ben_cang with fade
        "Những đoàn thuyền ra khơi, triều đình dần mất kiểm soát trước tầng lớp thương nhân phú hộ."
        "Hoàng Đế" "Có lẽ, thời đại của ta đã qua... và một kỷ nguyên mới đang đến."
        "Hoàng Đế" "(Ta sẽ nhớ những bộ ria giả đó...)"
        $ persistent.chapter_3_unlocked = True
        $ renpy.save_persistent()
        jump next_stage_3

    elif feudal_choice1_a is True and feudal_choice2_b is True and feudal_choice3_a is True:
        stop music fadeout 1.0
        scene bg cung_dien with fade
        "Vương quyền tuyệt đối, triều đình an định nhưng dân trí thấp, thương nghiệp tàn lụi."
        "Hoàng Đế" "Miễn là thiên hạ còn sợ Trẫm, thì giang sơn này vẫn còn yên ổn."
        "Ending 3a: Bạo chúa."
        $ persistent.chapter_3_unlocked = True
        $ renpy.save_persistent()
        return

    else:
        stop music fadeout 1.0
        scene bg vuon_hoa with fade
        "Triều đại tồn tại nhiều thế hệ, thịnh rồi suy, yên bình nhưng lặng lẽ."
        "Hoàng Đế" "Trẫm đã giữ được cơ đồ... nhưng chẳng biết liệu con cháu có còn giữ được đạo lý."
        "Ending 3b: Trẫm đã có thể làm tốt hơn..."
        $ persistent.chapter_3_unlocked = True
        $ renpy.save_persistent()
        return

label next_stage_3:
    scene black with fade
    "Sau hàng thế kỷ dưới ách phong kiến, tầng lớp thương nhân và trí thức trỗi dậy. Họ đặt câu hỏi về quyền lực tuyệt đối của vua chúa. Những cỗ máy hơi nước, nhà máy dệt, ngân hàng đầu tiên... đã mở ra một thời đại mới."
    jump tu_ban_age

label tu_ban_age:
    "Chương 4"
    "Cổ máy công nghiệp và con người"
    scene bg van_phong with fade
    play music "audio/dishonored.mp3" fadein 1.0 volume 0.5
    show thu_ky neutral
    "Thư ký" "Có người muốn gặp ông, thưa ngài thủ tướng."
    hide thu_ky with fade
    show khoa_hoc delight
    "Nhà khoa học" "Thưa ngài thủ tướng, chúng ta cuối cùng đã hoàn thiện phát minh mới nhất!"
    "Nhà khoa học" "Thứ này sẽ làm thay đổi cả thế giới!"
    show khoa_hoc delight at left with moveoutleft
    show robot neutral with fade
    "Nhà khoa học" "Xin giới thiệu cho ngài: \"Người máy\"!"
    "Nhà khoa học" "Đây là mẫu thử đầu tiên, hiện tại chỉ có thể dùng cho bưng bê đồ đạc đơn giản."
    hide khoa_hoc delight
    hide robot neutral
    show mc thu_tuong
    "Thủ tướng" "Rất tuyệt vời! Với thứ này, chúng ta có thể lắp đặt cho các nhà máy ở khắp mọi nơi!"
    "Thủ tướng" "(Nhưng mà, liệu thứ máy móc vô hồn như vậy có thể thay thế được con người hay không?)"
    "Thủ tướng" "(Ta phải chọn hướng đi đúng đắn.)"

    menu:
        "Hãy để các tập đoàn tư nhân đầu tư thoải mái vào công nghệ mới.":
            $ capitalism_phase_1a = True
            "Thủ tướng" "Tự do thương nghiệp sẽ mang lại của cải. Chỉ cần thu thuế cho mỗi người máy được sản xuất. Đất nước sẽ nhanh chóng thịnh vượng!"
            show khoa_hoc delight at left
            "Nhà khoa học" "Một sáng kiến hay! Tôi sẽ rao bán phát minh này cho các tập đoàn tư nhân, còn ngài sẽ lo phần thu thuế."
            "Nhà khoa học" "Mong là tôi cũng được chia một phần nhỏ, thưa ngài thủ tướng :>."
            "Thủ tướng" "(Biết ngay mà. Cứ nghe đến tiền là sáng mắt.)"
            jump capitalism_phase_2

        "Ưu tiên giáo dục các kỹ sư, phát triển công nghệ mạnh mẽ hơn.":
            $ capitalism_phase_1b = True
            "Thủ tướng" "Chúng ta cần trí tuệ hơn là vàng bạc. Hãy mở học viện cơ khí ngay. Ta cần phải phát triển công nghệ này mạnh hơn nữa."
            show khoa_hoc delight at left
            "Nhà khoa học" "Thật đáng khâm phục, ngài thủ tướng! Quả là một quyết định sáng suốt!"
            jump capitalism_phase_2

        "Công nghệ này không được phép tồn tại, tiếp tục sử dụng lao động thủ công.":
            $ capitalism_phase_1c = True
            "Thủ tướng" "Ta không muốn nhìn thấy người dân bị máy móc thay thế. Đem tiêu hủy chúng ngay!"
            show khoa_hoc displease at left
            "Nhà khoa học" "Nhưng... thưa ngài, chúng ta sẽ tụt lại phía sau thế giới!"
            jump capitalism_phase_2

label capitalism_phase_2:
    scene black with fade
    "Một thời gian sau..."
    show bg bieu_tinh with fade
    play sound "audio/angry_crowd.mp3" fadein 1.0 volume 0.5 loop
    "Trước cửa văn phòng thủ tướng... "
    "Phái đoàn công nhân" "NGÀI THỦ TƯỚNG! LƯƠNG CỦA CHÚNG TÔI QUÁ THẤP!"
    "Phái đoàn công nhân" "CHÚNG TÔI CHẲNG THỂ MUA NỔI MỘT Ổ BÁNH MÌ CHỈ VỚI MỘT NGÀY LƯƠNG!"
    "Phái đoàn công nhân" "CON CÁI CHÚNG TÔI SẼ CHẾT ĐÓI HẾT!"
    "Phái đoàn công nhân" "CHÚNG TÔI MUỐN ĐƯỢC ĂN, ĐƯỢC ĂN, ĐƯỢC ĂN!!!"
    scene bg van_phong with fade
    show thu_ky neutral
    "Thư ký" "Không ổn rồi, thưa thủ tướng. Bọn họ đang bao vây ở ngoài văn phòng của chúng ta."
    "Thư ký" "Ngài nên làm gì đó đi."
    show thu_ky neutral at right with moveoutright
    show mc thu_tuong
    "Thủ tướng" "(Công nhân đang biểu tình làm loạn ngoài kia.)"
    "Thủ tướng" "(Nếu không xử lý khôn khéo, chẳng mấy chốc mà máu đổ trên đường phố...)"
    
    menu:  
        "Tăng lương, giảm giờ làm cho công nhân.":
            $ capitalism_phase_2a = True
            stop sound fadeout 2.0
            scene bg bieu_tinh with fade 
            "Thủ tướng" "Tôi hiểu nỗi khổ của các người. Từ hôm nay, giờ làm sẽ giảm và lương sẽ tăng!"
            "Phái đoàn công nhân" "CẢM ƠN NGÀI THỦ TƯỚNG!"
            show thu_ky neutral
            "Thư ký" "Thưa ngài, các chủ doanh nghiệp sẽ không hài lòng, lợi nhuận của họ giảm mạnh..."
            "Thủ tướng" "Của cải chẳng là gì nếu quốc gia này hỗn loạn."
            jump capitalism_phase_3

        "Đàn áp biểu tình, kể cả có phải đổ máu.":
            $ capitalism_phase_2b = True
            "Thủ tướng" "Chính phủ sẽ không nhân nhượng với bọn phản động. Giải quyết bọn chúng đi."
            scene black with fade
            play audio "audio/gunshot.mp3"
            play sound "audio/crowd_panic.mp3" fadein 2.0 loop
            "Tiếng súng vang vọng đất trời."
            "Phái đoàn công nhân" "KHÔNG!!!"
            show thu_ky with_gun
            "Thư ký" "Thưa ngài, đã có thương vong... nhưng trật tự được lập lại."
            "Thủ tướng" "(Trật tự ư...? Hay chỉ là im lặng trước bão tố?)"
            stop sound
            jump capitalism_phase_3

        "Phớt lờ bọn họ, mọi thứ sẽ đâu vào đấy.":
            $ capitalism_phase_2c = True
            "Thủ tướng" "Không cần can thiệp. Thị trường rồi sẽ tự điều chỉnh thôi."
            "Thư ký" "Nhưng thưa ngài, các cuộc đình công đang lan ra khắp thành phố..."
            "Thủ tướng" "Cứ để họ la hét. Khi bụng đói, họ sẽ quay lại làm việc thôi."
            hide mc thu_tuong
            hide thu_ky neutral
            play audio "audio/molotov.mp3"
            "Tiếng la hét vang vọng khắp đường phố, xen lẫn tiếng kính vỡ và khói lửa..."
            stop sound
            jump capitalism_phase_3

label capitalism_phase_3:
    scene black with fade
    "Một thời gian sau..."
    scene bg van_phong with fade
    show thu_ky neutral
    "Thư ký" "Cà phê của ông đây, ngài thủ tướng-"
    show tai_chinh panic with moveinright
    hide thu_ky neutral with moveoutleft
    "Cố vấn tài chính" "Nguy to rồi, ngài thủ tướng!"
    "Thư ký" "Này! Cẩn thận chứ!"
    "Cố vấn tài chính" "Chúng ta đang đang bước vào thời kì khủng hoảng!"
    "Cố vấn tài chính" "Ngân hàng sụp đổ, thất nghiệp ở khắp nơi, nhân dân đói khổ."
    "Cố vấn tài chính" "Ngài cần phải đưa ra quyết định càng sớm càng tốt!"
    show tai_chinh panic at right with moveoutright
    show mc thu_tuong
    "Thủ tướng" "(Đất nước đang trên bờ vực sụp đổ.)"
    "Thủ tướng" "(Ta phải làm gì để cứu cái đất nước này khỏi tai họa sắp tới đây...)"

    menu:
        "Quốc hữu hóa ngân hàng, cứu trợ đồng bào nghèo khó.":
            $ capitalism_phase_3a = True 
            "Thủ tướng" "Tài sản của quốc gia không thể nằm trong tay một nhóm người. Hãy quốc hữu hóa ngân hàng!"
            "Cố vấn tài chính" "Nhưng thưa ngài, các tập đoàn lớn sẽ nổi giận..."
            "Thủ tướng" "Để mặc họ! Dân chúng mới là linh hồn của đất nước này."
            scene black with fade
            "Tin tức loan đi: chính phủ can thiệp sâu vào kinh tế, phân phát lương thực cứu trợ nạn đói."
            jump capitalism_phase_4

        "Giảm thuế doanh nghiệp, kích thích đầu tư.":
            $ capitalism_phase_3b = True
            "Thủ tướng" "Chúng ta cần phải khôi phục lòng tin của giới chức tư sản. Hãy giảm thuế doanh nghiệp!"
            "Cố vấn tài chính" "Như vậy, khoảng cách giàu nghèo sẽ ngày càng lớn, thưa ngài..."
            "Thủ tướng" "Nếu kinh tế phát triển, mọi người đều có lợi. Dòng tiền sẽ tự chảy về nơi cần thiết thôi."
            scene black with fade
            play sound "audio/angry_crowd.mp3" fadein 1.0 volume 0.5
            "Tuy nhiên, trong bóng tối, hàng vạn người thất nghiệp tiếp tục đổ ra đường."
            stop sound fadeout 1.0
            jump capitalism_phase_4

        "Đổ lỗi cho kẻ thù bên ngoài, xây dựng lực lượng quân đội chuẩn bị chiến tranh.":
            $ capitalism_phase_3c = True
            "Thủ tướng" "Kẻ thù không nằm trong phố chợ, mà ở ngoài biên giới! Hãy chuẩn bị cho chiến tranh!"
            "Cố vấn tài chính" "Thưa ngài... điều này có thể cứu được kinh tế, nhưng cũng sẽ châm ngòi cho thảm họa về sau."
            "Thủ tướng" "Dân tộc cần niềm tin, và quân đội sẽ mang lại điều đó!"
            scene black with fade
            play sound "audio/military_marching.mp3" fadein 1.0 volume 0.5
            "Tiếng rầm rập giày lính vang lên khắp quảng trường. Cờ đỏ tung bay trong khí thế sục sôi..."
            stop sound fadeout 1.0
            jump capitalism_phase_4


label capitalism_phase_4:
    stop music fadeout 1.0
    scene black with fade
    "Thời khắc cuối cùng sắp đến."
    "Bạn có chắc về những lựa chọn của mình?"
    "Những quyết định của bạn đã làm thay đổi xã hội."
    "Liệu bạn vẫn giữ vững lương tâm trong sáng, hay trở nên tha hóa cực đoan?"
    "Giờ thì...chiêm ngưỡng thành quả, hay hậu quả của chính bạn."

    if capitalism_phase_1b is True and capitalism_phase_2a is True and capitalism_phase_3a is True:
        jump socialism_ending
    elif capitalism_phase_1a is True and capitalism_phase_2c is True and capitalism_phase_3b is True:
        jump chaotic_capitalism_ending
    elif capitalism_phase_1c is True and capitalism_phase_2b is True and capitalism_phase_3c is True:
        jump fascism_ending
    else:
        jump decayed_capitalism_ending

label socialism_ending:
    scene bg revolution with fade
    play music "audio/soviet_anthem.mp3" fadein 1.0 volume 0.5
    "Dưới ngọn cờ đỏ, nhân dân bắt đầu viết nên chương mới của lịch sử."
    "Công bằng, đoàn kết và hy vọng lan tỏa khắp nơi."
    show mc cong_san
    "Tân đảng viên" "Công nhân và nhân dân lao động mới chính là chủ nhân của đất nước này!"
    "Ending 4a: XÃ HỘI CHỦ NGHĨA - Thế giới mới được khai sinh."
    $ persistent.chapter_4_unlocked = True
    $ renpy.save_persistent()
    return

label chaotic_capitalism_ending:
    scene bg van_phong with fade
    "Thủ tướng" "Thư ký? Cô đang ở đâu? Mau pha cà phê cho tôi!"
    show thu_ky neutral with fade
    "Thư ký" "..."
    "Thủ tướng" "Cô đây rồi! Giờ mang cà phê cho tôi."
    play sound "audio/suspense.mp3"
    show thu_ky with_gun
    "Thủ tướng" "Huh?! Cô...cô đang làm gì vậy..."
    play music "audio/assassination.mp3" volume 0.5
    "Thư ký" "Ông đúng là một tên bất tài."
    "Thư ký" "Bọn ta đã hi vọng quá nhiều về ông."
    "Thư ký" "Và giờ thì nhìn xem? Đến cái việc quản lý bọn dân đen ông còn làm không xong."
    "Thư ký" "Nhưng không sao. Với sự biến mất của ông, bọn ta vẫn còn người để thay thế."
    "Thư ký" "Có lẽ, để mặc các tập đoàn muốn làm gì thì làm, không phải là ý tưởng hay nhỉ?"
    "Thư ký" "Lương lậu cũng khá là hậu hĩnh nữa."
    "Thủ tướng" "Cô...đồ phản bội! Tôi mà chết thì cả đất nước này sẽ truy sát cô!"
    "Thư ký" "Ông vẫn không hiểu sao? Ông chỉ là con lừa gắn mác người đại diện thôi."
    "Thư ký" "Còn những người đứng sau vung tiền cho ông là bọn ta."
    "Thư ký" "Giờ thì..."
    "Thủ tướng" "Khoan...đợi đã-"
    stop music
    scene black
    play sound "audio/gunshot.mp3"
    "..."    
    scene bg riots with fade
    play music "audio/industrial.mp3" fadein 1.0 volume 0.5
    "Sau cái chết của thủ tướng, các tập đoàn tranh giành quyền lực, khủng hoảng nối tiếp khủng hoảng."
    "Không ai điều khiển được dòng chảy hỗn loạn của lợi nhuận."
    "Ending 4b: TƯ BẢN HỖN LOẠN - Xã hội tan rã trong vòng xoáy đồng tiền."
    $ persistent.chapter_4_unlocked = True
    $ renpy.save_persistent()
    return

label decayed_capitalism_ending:
    scene bg palace_dark with fade
    play music "audio/warsaw.mp3" fadein 1.0 volume 0.5
    "Người dân cúi đầu trước quyền lực tuyệt đối."
    "Sự giàu sang phủ đầy bụi mục nát."
    show mc thu_tuong
    "Tân tổng thống" "Ta sẽ biến đất nước này trở nên vĩ đại hơn!"
    "Ending 4c: TƯ BẢN MỤC NÁT - Ổn định trong tăm tối."
    $ persistent.chapter_4_unlocked = True
    $ renpy.save_persistent()
    return

label fascism_ending:
    scene bg war with fade
    play music "audio/erika.mp3" volume 0.5
    "Tiếng súng và tiếng kèn hành quân vang vọng khắp châu lục."
    "Dưới lá cờ sắc máu, nhân loại lại rơi vào chiến tranh."
    show mc phat_xit
    "Tân đại tướng SS" "Heil Hitler!"
    "Ending 4d: PHÁT XÍT - Sức mạnh tuyệt đối, cái giá là linh hồn nhân loại."
    $ persistent.chapter_4_unlocked = True
    $ renpy.save_persistent()
    return


    # This ends the game.

    return
