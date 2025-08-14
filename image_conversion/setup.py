import os
from glob import glob
from setuptools import setup

package_name = 'image_conversion'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@email.com',
    description='Image conversion node with grayscale/color modes',
    license='MIT',
    entry_points={
        'console_scripts': [
            'image_conversion_node = image_conversion.image_conversion_node:main',
        ],
    },
)

