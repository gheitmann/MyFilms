# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml template for the My Films 6.1.3.0 (MP 1.39) port."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OTHER = os.path.join(ROOT, "_other")
SECTIONS = os.path.join(ROOT, "packaging", "sections.xml")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("c4f1a7d2-5b3e-4a9c-8d6f-2e1b0a9c8d7e")
VERSION = (6, 1, 3, 0)


def relpath(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent, major, minor, build, revision):
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items, kind, minimum, maximum, warn_only, message):
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def main():
    files = []
    for dirpath, _, names in os.walk(OTHER):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            dest = os.path.relpath(full, OTHER).replace(os.sep, "\\")
            files.append((relpath(full), dest))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    msg = "My Films 6.1.3.0 targets MediaPortal 1.39. Other MP1 releases are unverified."
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, msg)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, msg)

    root.append(copy.deepcopy(ET.parse(SECTIONS).getroot()))

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "My Films 6.1.3.0 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "Guzzi; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/MyFilms"
    ET.SubElement(general, "ForumPage").text = ""
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "My Films is a movie catalog plugin for MediaPortal (Ant Movie Catalog / AMCUpdater support, "
        "covers, fanart, trailers, subtitles, Trakt/OnlineVideos/SubCentral integration, database "
        "backends). Unofficial MediaPortal 1.39 port of My Films 6.1.2 (Guzzi).")
    ET.SubElement(general, "VersionDescription").text = (
        "6.1.3.0: MediaPortal 1.39 port of My Films 6.1.2 (GuzziMP/my-films, 2017). "
        "Build fixes: .NET 4.7.2, NLog 1.0 (1.39) instead of NLog 4.2.3, 1.39 MediaInfoWrapper "
        "(Duration), WScript.Shell late binding instead of IWshRuntimeLibrary COMReference, "
        "CompatibleVersion 1.39.0.0. AnyCPU. 6.1.3.0 ships GoogleTranslateAPI.dll 0.3.0.100 in "
        "%Plugins%\\Windows (Grabber.dll referenced it but the package did not contain it). "
        "Verified in the 1.39 x86 and x64 clients: MyFilms.dll 6.1.3.0 loads, MyFilms.log reports "
        "MediaPortal V1.39.0.0 and MyFilms.Init() completed.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-18T00:00:00"
    ET.SubElement(general, "Tags").text = "myfilms,movies,catalog,amc"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    group = ET.SubElement(items, "GroupItem", Name="Default")
    ET.SubElement(group, "ParentGroup")
    ET.SubElement(group, "DisplayName").text = "Main"
    ET.SubElement(group, "DefaulChecked").text = "true"
    ET.SubElement(group, "Description").text = "My Films plugin"
    file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
    for local, destination in files:
        name = os.path.basename(local)
        item = ET.SubElement(file_items, "FileItem", InstallType="CopyFile",
                             SystemFile="false", Modified="true")
        ET.SubElement(item, "Param1")
        ET.SubElement(item, "UpdateOption").text = "AlwaysOverwrite"
        ET.SubElement(item, "LocalFileName").text = local
        uid = uuid.uuid5(NS, local)
        ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
        ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
