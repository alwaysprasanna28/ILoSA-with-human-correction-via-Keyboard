
source ~/.bashrc

roslaunch franka_human_friendly_controllers cartesian_variable_impedance_controller.launch robot_ip:=192.168.1.13 load_gripper:=True 



source ~/pyenvs/ilosa/bin/activate
cd impedance_control/ilosa_ws/src/IloSA/
python main.py

rostopic pub /franka_gripper/move/goal franka_gripper/MoveActionGoal "{goal: {width: 0.05, speed: 0.1}}" –once 


 python keyboard_teleop.py 
