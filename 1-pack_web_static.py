#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static."""
from datetime import datetime
from fabric.api import local, runs_once
import os


@runs_once
def do_pack():
    """Generate a .tgz archive from the contents of web_static."""
    if not os.path.isdir("web_static"):
        return None

    if not os.path.exists("versions"):
        local("mkdir -p versions")

    date = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(date)
    result = local(
        "tar -cvzf {} web_static".format(archive_path)
    )
    if result.succeeded:
        return archive_path
    return None
