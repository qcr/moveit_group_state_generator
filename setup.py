from setuptools import find_packages, setup

package_name = 'moveit_group_state_generator'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Alec Tutin',
    maintainer_email='a.tutin@qut.edu.au',
    description='A package containing tools for generating group states for MoveIt2.',
    license='Apache 2.0',
    extras_require={},
    entry_points={
        'console_scripts': [
            'generator = moveit_group_state_generator.generator:main',
        ],
    },
)
