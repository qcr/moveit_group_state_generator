# MoveIt2 Group State Generator

The purpose of this utility is to generate group states for MoveIt2.

## Usage Examples

### A simple robot with a single publisher to `/joint_states`

```console
$ ros2 run moveit_group_state_generator generator --ros-args -p group_name:=arm -p group_state_name:=stow -p output_file:="stow.xml"
```

Example output:

```xml
<group_state name="stow" group="arm">
    <joint name="arm_elbow_joint" value="2.7083023230182093" />
    <joint name="arm_shoulder_lift_joint" value="-0.7171042722514649" />
    <joint name="arm_shoulder_pan_joint" value="-1.9378889242755335" />
    <joint name="arm_wrist_1_joint" value="-3.5689221821227015" />
    <joint name="arm_wrist_2_joint" value="-1.5613363424884241" />
    <joint name="arm_wrist_3_joint" value="0.17864744365215302" />
</group_state>
```

### A complex robot with multiple publishers to the namespaced `/robot/joint_states`

This example is for a robot on the namespace `/robot` which is composed of a mobile base (which is not part of the move group), an arm, and a gripper.

All three of these components of the robot publish to `/robot/joint_states`, so a filter is required to ignore the joints on the mobile base.

```console
$ ros2 run moveit_group_state_generator generator --ros-args -r __ns:="/robot" -p group_name:=arm_with_gripper -p filter_joints:='(arm_|gripper_)' -p group_state_name:=stow -p output_file:="stow.xml"
```

Example output:

```xml
<group_state name="stow" group="arm_with_gripper">
    <joint name="arm_elbow_joint" value="2.7083023230182093" />
    <joint name="arm_shoulder_lift_joint" value="-0.7171042722514649" />
    <joint name="arm_shoulder_pan_joint" value="-1.9378889242755335" />
    <joint name="arm_wrist_1_joint" value="-3.5689221821227015" />
    <joint name="arm_wrist_2_joint" value="-1.5613363424884241" />
    <joint name="arm_wrist_3_joint" value="0.17864744365215302" />
    <joint name="gripper_joint" value="0.0058914730325341225" />
</group_state>
```

