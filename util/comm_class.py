import rospy
from std_msgs.msg import Int32


class Publisher:
    def __init__(self):
        self.pub_x1 = rospy.Publisher('x_pos_topic', Int32, queue_size=10)
        # self.pub_x2 = rospy.Publisher('x2_pos_topic', Int32, queue_size=10)
        self.pub_y1 = rospy.Publisher('y_pos_topic', Int32, queue_size=10)
        # self.pub_y2 = rospy.Publisher('y2_pos_topic', Int32, queue_size=10)
        self.pub_shot = rospy.Publisher('shot_topic', Int32, queue_size=10)
        # self.pub_direction = rospy.Publisher('direction_topic', Int32, queue_size=10)
        rospy.init_node('sender_node_pos', anonymous=True)

    def send_data_pos(self, baloon):
        x1 = baloon.x1
        x2 = baloon.x2
        y1 = baloon.y1
        y2 = baloon.y2
        
        msg_x1 = Int32()
        msg_x2 = Int32()
        msg_y1 = Int32()
        msg_y2 = Int32()

        # msg_x1.data = int((x1 + x2)/11)
        msg_x1.data = int((x1 + x2)/17)
        # msg_y1.data = int((y1 + y2)/6)
        msg_y1.data = int((y1 + y2)/9)
        # msg_y1.data = int(y1)
        # msg_x2.data = int(x2)

        self.pub_x1.publish(msg_x1)
        # self.pub_x2.publish(msg_x2)
        self.pub_y1.publish(msg_y1)
        # self.pub_y2.publish(msg_y2)

        rospy.loginfo(f"X1 gönderildi: {msg_x1.data}")
        # rospy.loginfo(f"X2 gönderildi: {msg_x2.data}")
        rospy.loginfo(f"Y1 gönderildi: {msg_y1.data}")
        # rospy.loginfo(f"Y2 gönderildi: {msg_y2.data}")
        
    def send_data_shot(self, shot):
        msg_shot = Int32()
        if shot == 1:
            msg_shot.data = int(shot)
            self.pub_shot.publish(msg_shot)
            shot = 0
            msg_shot.data = int(shot)
            
        else:
            shot = 0
        self.pub_shot.publish(msg_shot)
        rospy.loginfo(f"Atış Bilgisi: {msg_shot.data}")
    
    def send_engagement_direction(self,mod_rotation):
        msg_direction = Int32()
        if mod_rotation == "A":
            msg_direction.data = 45
        else:
            msg_direction.data = 315
        self.pub_x1.publish(msg_direction)
        rospy.loginfo(f"Atış Bilgisi: {msg_direction.data}")