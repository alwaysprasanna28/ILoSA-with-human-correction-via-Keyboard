"""
Authors: Giovanni Franzese & Anna Mészáros, May 2022
Email: g.franzese@tudelft.nl
Cognitive Robotics, TU Delft
This code is part of TERI (TEaching Robots Interactively) project
"""
#%%
from ILoSA import ILoSA
import time
import rospy
from geometry_msgs.msg import PoseStamped
#%%
if __name__ == '__main__':
   rospy.init_node('ILoSA', anonymous=True)
   ILoSA=ILoSA()
   ILoSA.connect_ROS()
   time.sleep(5)
   # ILoSA.home_gripper()
   #%%
   print("Recording of Nullspace contraints")
   saved_nullspace = ILoSA.Record_NullSpace()
   #%%    
   time.sleep(1)
   if saved_nullspace and getattr(ILoSA.recorded_traj, "size", 0) > 0:
       print("Reset to the starting cartesian position")
       start = PoseStamped()
       start.pose.position.x = ILoSA.recorded_traj[0, 0]
       start.pose.position.y = ILoSA.recorded_traj[0, 1]
       start.pose.position.z = ILoSA.recorded_traj[0, 2]
       if getattr(ILoSA, "recorded_ori", None) is not None and len(ILoSA.recorded_ori) > 0:
           start.pose.orientation.w = ILoSA.recorded_ori[0, 0]
           start.pose.orientation.x = ILoSA.recorded_ori[0, 1]
           start.pose.orientation.y = ILoSA.recorded_ori[0, 2]
           start.pose.orientation.z = ILoSA.recorded_ori[0, 3]
       else:
           start.pose.orientation.w = ILoSA.cart_ori[0]
           start.pose.orientation.x = ILoSA.cart_ori[1]
           start.pose.orientation.y = ILoSA.cart_ori[2]
           start.pose.orientation.z = ILoSA.cart_ori[3]
       ILoSA.go_to_pose(start)
   else:
       print("Skipping reset: nullspace demo was discarded or empty.")
   #%%
   time.sleep(1)
   print("Record of the cartesian trajectory")
   ILoSA.Record_Demonstration()    


   #%%
   time.sleep(1)
   print("Save the data")
   ILoSA.save()
   #%%
   time.sleep(1)
   print("Load the data")
   ILoSA.load()   
   #%%
   time.sleep(1)
   print("Train the Gaussian Process Models")
   ILoSA.Train_GPs()
   ILoSA.save_models()
   ILoSA.find_alpha()
   #%%
   time.sleep(1)
   ILoSA.go_to_start()
   #%%
   time.sleep(1)
   print("Interactive Control Starting")
   ILoSA.Interactive_Control()



