#!/bin/bash
# Install ROS2 dependencies
sudo apt update && sudo apt install -y python3-colcon-common-extensions
pip install -r requirements.txt
echo "Setup complete. You can now launch UAV simulation and start coding in VS Code."
