from setuptools import find_packages, setup

package_name = 'py_pubsub1'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='astrolau',
    maintainer_email='astrolau@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publicadorcito = py_pubsub1.pub:main',
            'suscriptorcito = py_pubsub1.sus:main',
            'publicador = py_pubsub1.pub_ang:main',
            'suscriptor = py_pubsub1.sub_ang:main', 
            'client = py_pubsub1.client:main',
            'server = py_pubsub1.server:main'
        ],
    },
)
#talker = py_pubsub.publisher_member_function:main' -> se cambia por