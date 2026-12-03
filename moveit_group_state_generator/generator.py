#!/usr/bin/env python3

# Copyright (C) 2026 Queensland University of Technology
# 
# Licensed under the Apache License, Version 2.0 (the "License");
# You may not use this file except in compliance with the License.
# You may obtain a copy of the License at
# 
#     http://www.apache.org/licenses/LICENSE-2.0
# 
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# 

# Author: Alec Tutin
# Date:   2026-12-03

import rclpy, re

from array import array
from pathlib import Path
from rclpy.node import Node, Parameter
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import JointState
from typing import List
from xml.etree import ElementTree


class GroupStateGenerator(Node):
    def __init__(self):
        super().__init__('group_state_generator')

        self.__group_state_name: str = self.declare_parameter('group_state_name', Parameter.Type.STRING).value
        self.__group_name: str = self.declare_parameter('group_name', Parameter.Type.STRING).value
        self.__filter_joints: str = self.declare_parameter('filter_joints', '').value
        output_file: str = self.declare_parameter('output_file', Parameter.Type.STRING).value
        collection_time: float = self.declare_parameter('collection_time', 5.0).value

        self.__output_path = Path(output_file).expanduser().absolute()

        if self.__output_path.exists():
            result: str = input('Output file exists... Do you wish to clear and overwrite it? [N/y]: ')

            if result.strip().lower() not in ['y', 'yes']:
                self.get_logger().info('Exiting without writing...')
                rclpy.try_shutdown()

                return

        qos = QoSProfile(
            depth=1,
            durability=DurabilityPolicy.TRANSIENT_LOCAL,
            history=HistoryPolicy.KEEP_LAST,
            reliability=ReliabilityPolicy.RELIABLE
        )

        self.__joint_states: dict[str, float] = {}

        self.create_subscription(JointState, 'joint_states', self.__on_joint_states, qos)
        
        self.create_timer(collection_time, self.__on_timer_finished)
        self.get_logger().info(f'Collecting joint state data for {collection_time:.2f} seconds...')

    def __on_joint_states(self, message: JointState) -> None:
        joint_names: List[str] = message.name
        positions: array[float] = message.position

        if len(joint_names) != len(positions):
            self.get_logger().error(f'Joint name and position lists are not of the same length!')

            return

        for i in range(len(joint_names)):
            self.__joint_states[joint_names[i]] = positions[i]

    def __on_timer_finished(self) -> None:
        filtered_states: dict[str, float] = {}
        
        if self.__filter_joints != '':
            filter = re.compile(self.__filter_joints)

            for name in self.__joint_states.keys():
                if filter.search(name):
                    filtered_states[name] = self.__joint_states[name]

        group_state = ElementTree.Element('group_state', {
            'name': self.__group_state_name,
            'group': self.__group_name
        })

        for name, value in filtered_states.items():
            ElementTree.SubElement(group_state, 'joint', {
                'name': name,
                'value': str(value)
            })
        
        tree = ElementTree.ElementTree(group_state)
        ElementTree.indent(tree, '    ')
        tree.write(self.__output_path, encoding="utf-8")

        self.get_logger().info(f'Group State successfully written to "{self.__output_path}"!')
        rclpy.try_shutdown()


def main() -> None:
    rclpy.init()
    rclpy.spin(GroupStateGenerator())
    rclpy.try_shutdown()

if __name__ == '__main__':
    main()

