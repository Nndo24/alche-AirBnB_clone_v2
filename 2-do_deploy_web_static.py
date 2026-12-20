#!/usr/bin/python3
"""Fabric script that distributes an archive to web servers."""
from fabric.api import env, put, run
import os

env.hosts = ['13.220.126.122', '18.171.235.6']
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Distribute an archive to web servers."""
    if not os.path.exists(archive_path):
        return False

    try:
        archive_filename = os.path.basename(archive_path)
        archive_name = archive_filename.split(".")[0]
        remote_tmp = "/tmp/{}".format(archive_filename)
        release_dir = "/data/web_static/releases/{}/".format(
            archive_name)

        put(archive_path, remote_tmp)
        run("mkdir -p {}".format(release_dir))
        run("tar -xzf {} -C {}".format(remote_tmp, release_dir))
        run("rm {}".format(remote_tmp))
        run("mv {}web_static/* {}".format(release_dir, release_dir))
        run("rm -rf {}web_static".format(release_dir))
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(
            release_dir))
        return True
    except Exception:
        return False
