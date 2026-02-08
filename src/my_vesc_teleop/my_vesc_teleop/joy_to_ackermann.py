import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from ackermann_msgs.msg import AckermannDriveStamped

class JoyToAckermann(Node):
    def __init__(self):
        super().__init__('joy_to_ackermann')
        
        # --- ตั้งค่าปุ่มและแกน (Config) ---
        self.axis_throttle = 1      # แกนคันเร่ง (ขึ้น-ลง)
        self.axis_steering = 3      # แกนเลี้ยว (ซ้าย-ขวา)
        self.button_deadman = 5     # ปุ่ม R1 (Deadman Switch)
        
        # --- ปรับความเร็วตรงนี้ครับ ---
        self.input_speed_mult = 1000.0   # <--- แก้เป็น 1000 แล้วครับ (ช้าลง ปลอดภัย)
        self.input_steer_mult = 0.8      # องศาเลี้ยว (ปรับลดได้ถ้าเลี้ยวไวไป)
        
        self.sub = self.create_subscription(Joy, '/joy', self.cb, 10)
        self.pub = self.create_publisher(AckermannDriveStamped, '/ackermann_cmd', 10)
        self.get_logger().info("Ready! Hold Button 5 to move. Speed limit: 1000")

    def cb(self, msg: Joy):
        ackermann_msg = AckermannDriveStamped()
        
        # 1. เช็คปุ่ม Deadman (R1 / ปุ่ม 5)
        is_safe = False
        if len(msg.buttons) > self.button_deadman:
            if msg.buttons[self.button_deadman] == 1:
                is_safe = True

        # 2. สั่งรถ
        if is_safe:
            # ถ้ากด R1 ค้าง -> วิ่งได้ (ความเร็ว max 1000)
            val_speed = msg.axes[self.axis_throttle]
            val_steer = msg.axes[self.axis_steering] 
            
            ackermann_msg.drive.speed = val_speed * self.input_speed_mult
            ackermann_msg.drive.steering_angle = val_steer * self.input_steer_mult
        else:
            # ถ้าปล่อย R1 -> หยุดทันที
            ackermann_msg.drive.speed = 0.0
            ackermann_msg.drive.steering_angle = 0.0

        self.pub.publish(ackermann_msg)

def main(args=None):
    rclpy.init(args=args)
    node = JoyToAckermann()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
