# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import warnings

from tencentcloud.common.abstract_model import AbstractModel


class AgentMetricChart(AbstractModel):
    r"""Agent time series chart

    """

    def __init__(self):
        r"""
        :param _Key: <p>Chart ID</p>
        :type Key: str
        :param _Title: <p>Chart title</p>
        :type Title: str
        :param _Unit: <p>Unit</p>
        :type Unit: str
        :param _IsMultiLine: <p>Whether multiple curves are displayed</p>
        :type IsMultiLine: bool
        :param _Series: <p>List of time series data points</p>
        :type Series: list of AgentMetricPoint
        """
        self._Key = None
        self._Title = None
        self._Unit = None
        self._IsMultiLine = None
        self._Series = None

    @property
    def Key(self):
        r"""<p>Chart ID</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Title(self):
        r"""<p>Chart title</p>
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Unit(self):
        r"""<p>Unit</p>
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def IsMultiLine(self):
        r"""<p>Whether multiple curves are displayed</p>
        :rtype: bool
        """
        return self._IsMultiLine

    @IsMultiLine.setter
    def IsMultiLine(self, IsMultiLine):
        self._IsMultiLine = IsMultiLine

    @property
    def Series(self):
        r"""<p>List of time series data points</p>
        :rtype: list of AgentMetricPoint
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Title = params.get("Title")
        self._Unit = params.get("Unit")
        self._IsMultiLine = params.get("IsMultiLine")
        if params.get("Series") is not None:
            self._Series = []
            for item in params.get("Series"):
                obj = AgentMetricPoint()
                obj._deserialize(item)
                self._Series.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentMetricPoint(AbstractModel):
    r"""Agent chart data point

    """

    def __init__(self):
        r"""
        :param _Name: <p>Unix timestamp in seconds</p>
        :type Name: int
        :param _Data: <p>Metric value</p>
        :type Data: float
        :param _Type: <p>Series name in multi-curve scenarios</p>
        :type Type: str
        """
        self._Name = None
        self._Data = None
        self._Type = None

    @property
    def Name(self):
        r"""<p>Unix timestamp in seconds</p>
        :rtype: int
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Data(self):
        r"""<p>Metric value</p>
        :rtype: float
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Type(self):
        r"""<p>Series name in multi-curve scenarios</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Data = params.get("Data")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentOverviewItem(AbstractModel):
    r"""Agent overview metric card.

    """

    def __init__(self):
        r"""
        :param _Key: <p>Metric identifier, such as agent_call, model_call, model_error_rate, model_avg_latency, token_total, and avg_token_per_model.</p>
        :type Key: str
        :param _Label: <p>Metric display name.</p>
        :type Label: str
        :param _Value: <p>Metric value.</p>
        :type Value: float
        :param _Unit: <p>Unit, such as % and s.</p>
        :type Unit: str
        :param _Yoy: <p>Percentage change compared to the previous period or the same period last year.</p>
        :type Yoy: float
        :param _DeltaSemantic: <p>Change semantics: higherIsBetter or lowerIsBetter.</p>
        :type DeltaSemantic: str
        """
        self._Key = None
        self._Label = None
        self._Value = None
        self._Unit = None
        self._Yoy = None
        self._DeltaSemantic = None

    @property
    def Key(self):
        r"""<p>Metric identifier, such as agent_call, model_call, model_error_rate, model_avg_latency, token_total, and avg_token_per_model.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Label(self):
        r"""<p>Metric display name.</p>
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label

    @property
    def Value(self):
        r"""<p>Metric value.</p>
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Unit(self):
        r"""<p>Unit, such as % and s.</p>
        :rtype: str
        """
        return self._Unit

    @Unit.setter
    def Unit(self, Unit):
        self._Unit = Unit

    @property
    def Yoy(self):
        r"""<p>Percentage change compared to the previous period or the same period last year.</p>
        :rtype: float
        """
        return self._Yoy

    @Yoy.setter
    def Yoy(self, Yoy):
        self._Yoy = Yoy

    @property
    def DeltaSemantic(self):
        r"""<p>Change semantics: higherIsBetter or lowerIsBetter.</p>
        :rtype: str
        """
        return self._DeltaSemantic

    @DeltaSemantic.setter
    def DeltaSemantic(self, DeltaSemantic):
        self._DeltaSemantic = DeltaSemantic


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Label = params.get("Label")
        self._Value = params.get("Value")
        self._Unit = params.get("Unit")
        self._Yoy = params.get("Yoy")
        self._DeltaSemantic = params.get("DeltaSemantic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentZoneProjectMetric(AbstractModel):
    r"""Call details of a single Agent project under the site.

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _ProjectName: <p>Project name.</p>
        :type ProjectName: str
        :param _AgentCall: <p>Number of Agent calls.</p>
        :type AgentCall: int
        :param _ModelCall: <p>Number of model calls.</p>
        :type ModelCall: int
        """
        self._ProjectId = None
        self._ProjectName = None
        self._AgentCall = None
        self._ModelCall = None

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ProjectName(self):
        r"""<p>Project name.</p>
        :rtype: str
        """
        return self._ProjectName

    @ProjectName.setter
    def ProjectName(self, ProjectName):
        self._ProjectName = ProjectName

    @property
    def AgentCall(self):
        r"""<p>Number of Agent calls.</p>
        :rtype: int
        """
        return self._AgentCall

    @AgentCall.setter
    def AgentCall(self, AgentCall):
        self._AgentCall = AgentCall

    @property
    def ModelCall(self):
        r"""<p>Number of model calls.</p>
        :rtype: int
        """
        return self._ModelCall

    @ModelCall.setter
    def ModelCall(self, ModelCall):
        self._ModelCall = ModelCall


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._ProjectName = params.get("ProjectName")
        self._AgentCall = params.get("AgentCall")
        self._ModelCall = params.get("ModelCall")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AnalysisFilter(AbstractModel):
    r"""Analysis query filter conditions.

    """

    def __init__(self):
        r"""
        :param _Key: <p>Filter field name, such as domain, host, and functionName.</p>
        :type Key: str
        :param _Operator: <p>Operator: equals, notEquals, include, notInclude, startWith, notStartWith, endWith, notEndWith.</p>
        :type Operator: str
        :param _Value: <p>List of filter values.</p>
        :type Value: list of str
        """
        self._Key = None
        self._Operator = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>Filter field name, such as domain, host, and functionName.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Operator(self):
        r"""<p>Operator: equals, notEquals, include, notInclude, startWith, notStartWith, endWith, notEndWith.</p>
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

    @property
    def Value(self):
        r"""<p>List of filter values.</p>
        :rtype: list of str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Operator = params.get("Operator")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindDatabaseRequest(AbstractModel):
    r"""BindDatabase request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID. It must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p><p>Database ID. Only databases in the READY state can be bound.</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID. It must be in the same site as the database.</p>
        :type ProjectId: str
        :param _Alias: <p>Environment variable prefix. It must start with a letter and contain only letters, digits, and underscores, with a maximum length of 63 characters. It must be unique within a project. Default value: MY_PG.</p><p>Environment variable prefix. Default value: MY_PG. It must match ^[A-Za-z][A-Za-z0-9_]{0,62}$ and be unique within a project.</p>
        :type Alias: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID. It must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p><p>Database ID. Only databases in the READY state can be bound.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID. It must be in the same site as the database.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Environment variable prefix. It must start with a letter and contain only letters, digits, and underscores, with a maximum length of 63 characters. It must be unique within a project. Default value: MY_PG.</p><p>Environment variable prefix. Default value: MY_PG. It must match ^[A-Za-z][A-Za-z0-9_]{0,62}$ and be unique within a project.</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindDatabaseResponse(AbstractModel):
    r"""BindDatabase response structure.

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>Binding record ID, starting with pgbind-.</p><p>Binding record ID, starting with pgbind-</p>
        :type BindingId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID</p>
        :type ProjectId: str
        :param _Alias: <p>Prefix of the bound environment variable.</p><p>Alias</p>
        :type Alias: str
        :param _CreatedOn: <p>Creation time.</p><p>Creation time, in ISO 8601 format</p>
        :type CreatedOn: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None
        self._CreatedOn = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>Binding record ID, starting with pgbind-.</p><p>Binding record ID, starting with pgbind-</p>
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Prefix of the bound environment variable.</p><p>Alias</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p><p>Creation time, in ISO 8601 format</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._CreatedOn = params.get("CreatedOn")
        self._RequestId = params.get("RequestId")


class BindKVNamespaceToProjectRequest(AbstractModel):
    r"""BindKVNamespaceToProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _ProjectId: <p>ID of the project under the same site. It must contain at least one non-whitespace character.</p>
        :type ProjectId: str
        :param _VarName: <p>Binding variable name. It contains 1 to 63 letters, digits, or underscores, and cannot start with a digit. The exact name MAKERS_KV_CACHE is reserved for cache (case-sensitive).</p>
        :type VarName: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None
        self._VarName = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>ID of the project under the same site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def VarName(self):
        r"""<p>Binding variable name. It contains 1 to 63 letters, digits, or underscores, and cannot start with a digit. The exact name MAKERS_KV_CACHE is reserved for cache (case-sensitive).</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindKVNamespaceToProjectResponse(AbstractModel):
    r"""BindKVNamespaceToProject response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class BlobStoragePoint(AbstractModel):
    r"""Blob storage capacity snapshot point

    """

    def __init__(self):
        r"""
        :param _SnapshotTime: <p>Snapshot time.</p>
        :type SnapshotTime: str
        :param _TotalSizeBytes: <p>Total storage size, in bytes.</p>
        :type TotalSizeBytes: int
        :param _ObjectCount: <p>Total number of objects.</p>
        :type ObjectCount: int
        """
        self._SnapshotTime = None
        self._TotalSizeBytes = None
        self._ObjectCount = None

    @property
    def SnapshotTime(self):
        r"""<p>Snapshot time.</p>
        :rtype: str
        """
        return self._SnapshotTime

    @SnapshotTime.setter
    def SnapshotTime(self, SnapshotTime):
        self._SnapshotTime = SnapshotTime

    @property
    def TotalSizeBytes(self):
        r"""<p>Total storage size, in bytes.</p>
        :rtype: int
        """
        return self._TotalSizeBytes

    @TotalSizeBytes.setter
    def TotalSizeBytes(self, TotalSizeBytes):
        self._TotalSizeBytes = TotalSizeBytes

    @property
    def ObjectCount(self):
        r"""<p>Total number of objects.</p>
        :rtype: int
        """
        return self._ObjectCount

    @ObjectCount.setter
    def ObjectCount(self, ObjectCount):
        self._ObjectCount = ObjectCount


    def _deserialize(self, params):
        self._SnapshotTime = params.get("SnapshotTime")
        self._TotalSizeBytes = params.get("TotalSizeBytes")
        self._ObjectCount = params.get("ObjectCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlobTimeSeriesItem(AbstractModel):
    r"""Blob request and traffic time series data points

    """

    def __init__(self):
        r"""
        :param _TimeBucket: <p>Time bucket identifier.</p>
        :type TimeBucket: str
        :param _SimpleOps: <p>Number of simple (read) operations.</p>
        :type SimpleOps: int
        :param _ComplexOps: <p>Number of complex (write) operations.</p>
        :type ComplexOps: int
        :param _EgressBytes: <p>Public network outbound traffic (bytes).</p>
        :type EgressBytes: int
        :param _IngressBytes: <p>Inbound traffic (bytes).</p>
        :type IngressBytes: int
        """
        self._TimeBucket = None
        self._SimpleOps = None
        self._ComplexOps = None
        self._EgressBytes = None
        self._IngressBytes = None

    @property
    def TimeBucket(self):
        r"""<p>Time bucket identifier.</p>
        :rtype: str
        """
        return self._TimeBucket

    @TimeBucket.setter
    def TimeBucket(self, TimeBucket):
        self._TimeBucket = TimeBucket

    @property
    def SimpleOps(self):
        r"""<p>Number of simple (read) operations.</p>
        :rtype: int
        """
        return self._SimpleOps

    @SimpleOps.setter
    def SimpleOps(self, SimpleOps):
        self._SimpleOps = SimpleOps

    @property
    def ComplexOps(self):
        r"""<p>Number of complex (write) operations.</p>
        :rtype: int
        """
        return self._ComplexOps

    @ComplexOps.setter
    def ComplexOps(self, ComplexOps):
        self._ComplexOps = ComplexOps

    @property
    def EgressBytes(self):
        r"""<p>Public network outbound traffic (bytes).</p>
        :rtype: int
        """
        return self._EgressBytes

    @EgressBytes.setter
    def EgressBytes(self, EgressBytes):
        self._EgressBytes = EgressBytes

    @property
    def IngressBytes(self):
        r"""<p>Inbound traffic (bytes).</p>
        :rtype: int
        """
        return self._IngressBytes

    @IngressBytes.setter
    def IngressBytes(self, IngressBytes):
        self._IngressBytes = IngressBytes


    def _deserialize(self, params):
        self._TimeBucket = params.get("TimeBucket")
        self._SimpleOps = params.get("SimpleOps")
        self._ComplexOps = params.get("ComplexOps")
        self._EgressBytes = params.get("EgressBytes")
        self._IngressBytes = params.get("IngressBytes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlockProjectRequest(AbstractModel):
    r"""BlockProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Status: <p>Operation type. Currently, Ban indicates blocking a project, and Normal indicates unblocking a project.</p><p>Valid values:</p><ul><li>Ban: Block a project.</li><li>Normal: Unblock a project.</li></ul>
        :type Status: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Status = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>Operation type. Currently, Ban indicates blocking a project, and Normal indicates unblocking a project.</p><p>Valid values:</p><ul><li>Ban: Block a project.</li><li>Normal: Unblock a project.</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BlockProjectResponse(AbstractModel):
    r"""BlockProject response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class CancelDeploymentRequest(AbstractModel):
    r"""CancelDeployment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _DeploymentId: <p>Deployment ID. Only deployments in Pending or Process status can be canceled.</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>Deployment ID. Only deployments in Pending or Process status can be canceled.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CancelDeploymentResponse(AbstractModel):
    r"""CancelDeployment response structure.

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>ID of the canceled deployment</p>
        :type DeploymentId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>ID of the canceled deployment</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class CloudFunctionErrorRatePoint(AbstractModel):
    r"""Time series points of cloud function and Agent error rates

    """

    def __init__(self):
        r"""
        :param _Ts: <p>Bucket start time, UTC timestamp in milliseconds</p>
        :type Ts: int
        :param _ErrorCount: <p>Number of failed requests</p>
        :type ErrorCount: int
        :param _TotalCount: <p>Total number of requests</p>
        :type TotalCount: int
        :param _ErrorRate: <p>Error rate (0–1)</p>
        :type ErrorRate: float
        """
        self._Ts = None
        self._ErrorCount = None
        self._TotalCount = None
        self._ErrorRate = None

    @property
    def Ts(self):
        r"""<p>Bucket start time, UTC timestamp in milliseconds</p>
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def ErrorCount(self):
        r"""<p>Number of failed requests</p>
        :rtype: int
        """
        return self._ErrorCount

    @ErrorCount.setter
    def ErrorCount(self, ErrorCount):
        self._ErrorCount = ErrorCount

    @property
    def TotalCount(self):
        r"""<p>Total number of requests</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ErrorRate(self):
        r"""<p>Error rate (0–1)</p>
        :rtype: float
        """
        return self._ErrorRate

    @ErrorRate.setter
    def ErrorRate(self, ErrorRate):
        self._ErrorRate = ErrorRate


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._ErrorCount = params.get("ErrorCount")
        self._TotalCount = params.get("TotalCount")
        self._ErrorRate = params.get("ErrorRate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMaxAvgPoint(AbstractModel):
    r"""Time series points of maximum and average values for cloud functions and agents.

    """

    def __init__(self):
        r"""
        :param _Ts: <p>Bucket start time in UTC milliseconds.</p>
        :type Ts: int
        :param _Max: <p>Peak value in the interval.</p>
        :type Max: float
        :param _Avg: <p>Average value in the interval. If there are no invocations, the value is null.</p>
        :type Avg: float
        """
        self._Ts = None
        self._Max = None
        self._Avg = None

    @property
    def Ts(self):
        r"""<p>Bucket start time in UTC milliseconds.</p>
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Max(self):
        r"""<p>Peak value in the interval.</p>
        :rtype: float
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def Avg(self):
        r"""<p>Average value in the interval. If there are no invocations, the value is null.</p>
        :rtype: float
        """
        return self._Avg

    @Avg.setter
    def Avg(self, Avg):
        self._Avg = Avg


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Max = params.get("Max")
        self._Avg = params.get("Avg")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMemDurationPoint(AbstractModel):
    r"""Time series data points of resource usage for cloud functions and agents.

    """

    def __init__(self):
        r"""
        :param _Ts: <p>Bucket start time in UTC milliseconds timestamp.</p>
        :type Ts: int
        :param _Sum: <p>Resource usage (MB·ms).</p>
        :type Sum: float
        :param _GbSeconds: <p>Billing unit: GB·s.</p>
        :type GbSeconds: float
        """
        self._Ts = None
        self._Sum = None
        self._GbSeconds = None

    @property
    def Ts(self):
        r"""<p>Bucket start time in UTC milliseconds timestamp.</p>
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Sum(self):
        r"""<p>Resource usage (MB·ms).</p>
        :rtype: float
        """
        return self._Sum

    @Sum.setter
    def Sum(self, Sum):
        self._Sum = Sum

    @property
    def GbSeconds(self):
        r"""<p>Billing unit: GB·s.</p>
        :rtype: float
        """
        return self._GbSeconds

    @GbSeconds.setter
    def GbSeconds(self, GbSeconds):
        self._GbSeconds = GbSeconds


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Sum = params.get("Sum")
        self._GbSeconds = params.get("GbSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsData(AbstractModel):
    r"""Response body of cloud function and Agent time series metrics

    """

    def __init__(self):
        r"""
        :param _Interval: <p>Aggregation granularity: 5min, hour, and day.</p>
        :type Interval: str
        :param _Site: <p>Site region: mainland or intl.</p>
        :type Site: str
        :param _ProjectType: <p>Project type echo: cloud_function or agent. If not passed, the value is null.</p>
        :type ProjectType: str
        :param _Scope: <p>Query scope</p>
        :type Scope: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsScope`
        :param _StartTime: <p>Aligned query start UTC timestamp in milliseconds</p>
        :type StartTime: int
        :param _EndTime: <p>Aligned query end UTC timestamp in milliseconds</p>
        :type EndTime: int
        :param _Series: <p>Time series data of each metric</p>
        :type Series: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsSeries`
        """
        self._Interval = None
        self._Site = None
        self._ProjectType = None
        self._Scope = None
        self._StartTime = None
        self._EndTime = None
        self._Series = None

    @property
    def Interval(self):
        r"""<p>Aggregation granularity: 5min, hour, and day.</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Site(self):
        r"""<p>Site region: mainland or intl.</p>
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def ProjectType(self):
        r"""<p>Project type echo: cloud_function or agent. If not passed, the value is null.</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType

    @property
    def Scope(self):
        r"""<p>Query scope</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsScope`
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def StartTime(self):
        r"""<p>Aligned query start UTC timestamp in milliseconds</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>Aligned query end UTC timestamp in milliseconds</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Series(self):
        r"""<p>Time series data of each metric</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsSeries`
        """
        return self._Series

    @Series.setter
    def Series(self, Series):
        self._Series = Series


    def _deserialize(self, params):
        self._Interval = params.get("Interval")
        self._Site = params.get("Site")
        self._ProjectType = params.get("ProjectType")
        if params.get("Scope") is not None:
            self._Scope = CloudFunctionMetricsScope()
            self._Scope._deserialize(params.get("Scope"))
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Series") is not None:
            self._Series = CloudFunctionMetricsSeries()
            self._Series._deserialize(params.get("Series"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsScope(AbstractModel):
    r"""Scope of time series metric query for cloud functions and agents.

    """

    def __init__(self):
        r"""
        :param _AppId: <p>Account AppId.</p>
        :type AppId: str
        :param _ZoneId: <p>Site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        """
        self._AppId = None
        self._ZoneId = None
        self._ProjectId = None

    @property
    def AppId(self):
        r"""<p>Account AppId.</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ZoneId(self):
        r"""<p>Site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionMetricsSeries(AbstractModel):
    r"""Time series collection of metrics for cloud functions and agents (returned as needed based on the Metrics parameter)

    """

    def __init__(self):
        r"""
        :param _RequestCount: <p>Invocation count time series</p>
        :type RequestCount: list of CloudFunctionRequestCountPoint
        :param _Duration: <p>Execution duration (ms) time series</p>
        :type Duration: list of CloudFunctionMaxAvgPoint
        :param _MemUsage: <p>Memory usage time series</p>
        :type MemUsage: list of CloudFunctionMaxAvgPoint
        :param _MemDuration: <p>Resource usage time series</p>
        :type MemDuration: list of CloudFunctionMemDurationPoint
        :param _StatusCode: <p>Status code distribution time series</p>
        :type StatusCode: list of CloudFunctionStatusCodePoint
        :param _PathTop: <p>Top request paths</p>
        :type PathTop: list of CloudFunctionPathTopItem
        :param _ErrorRate: <p>Error rate time series</p>
        :type ErrorRate: list of CloudFunctionErrorRatePoint
        """
        self._RequestCount = None
        self._Duration = None
        self._MemUsage = None
        self._MemDuration = None
        self._StatusCode = None
        self._PathTop = None
        self._ErrorRate = None

    @property
    def RequestCount(self):
        r"""<p>Invocation count time series</p>
        :rtype: list of CloudFunctionRequestCountPoint
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount

    @property
    def Duration(self):
        r"""<p>Execution duration (ms) time series</p>
        :rtype: list of CloudFunctionMaxAvgPoint
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def MemUsage(self):
        r"""<p>Memory usage time series</p>
        :rtype: list of CloudFunctionMaxAvgPoint
        """
        return self._MemUsage

    @MemUsage.setter
    def MemUsage(self, MemUsage):
        self._MemUsage = MemUsage

    @property
    def MemDuration(self):
        r"""<p>Resource usage time series</p>
        :rtype: list of CloudFunctionMemDurationPoint
        """
        return self._MemDuration

    @MemDuration.setter
    def MemDuration(self, MemDuration):
        self._MemDuration = MemDuration

    @property
    def StatusCode(self):
        r"""<p>Status code distribution time series</p>
        :rtype: list of CloudFunctionStatusCodePoint
        """
        return self._StatusCode

    @StatusCode.setter
    def StatusCode(self, StatusCode):
        self._StatusCode = StatusCode

    @property
    def PathTop(self):
        r"""<p>Top request paths</p>
        :rtype: list of CloudFunctionPathTopItem
        """
        return self._PathTop

    @PathTop.setter
    def PathTop(self, PathTop):
        self._PathTop = PathTop

    @property
    def ErrorRate(self):
        r"""<p>Error rate time series</p>
        :rtype: list of CloudFunctionErrorRatePoint
        """
        return self._ErrorRate

    @ErrorRate.setter
    def ErrorRate(self, ErrorRate):
        self._ErrorRate = ErrorRate


    def _deserialize(self, params):
        if params.get("RequestCount") is not None:
            self._RequestCount = []
            for item in params.get("RequestCount"):
                obj = CloudFunctionRequestCountPoint()
                obj._deserialize(item)
                self._RequestCount.append(obj)
        if params.get("Duration") is not None:
            self._Duration = []
            for item in params.get("Duration"):
                obj = CloudFunctionMaxAvgPoint()
                obj._deserialize(item)
                self._Duration.append(obj)
        if params.get("MemUsage") is not None:
            self._MemUsage = []
            for item in params.get("MemUsage"):
                obj = CloudFunctionMaxAvgPoint()
                obj._deserialize(item)
                self._MemUsage.append(obj)
        if params.get("MemDuration") is not None:
            self._MemDuration = []
            for item in params.get("MemDuration"):
                obj = CloudFunctionMemDurationPoint()
                obj._deserialize(item)
                self._MemDuration.append(obj)
        if params.get("StatusCode") is not None:
            self._StatusCode = []
            for item in params.get("StatusCode"):
                obj = CloudFunctionStatusCodePoint()
                obj._deserialize(item)
                self._StatusCode.append(obj)
        if params.get("PathTop") is not None:
            self._PathTop = []
            for item in params.get("PathTop"):
                obj = CloudFunctionPathTopItem()
                obj._deserialize(item)
                self._PathTop.append(obj)
        if params.get("ErrorRate") is not None:
            self._ErrorRate = []
            for item in params.get("ErrorRate"):
                obj = CloudFunctionErrorRatePoint()
                obj._deserialize(item)
                self._ErrorRate.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionPathTopItem(AbstractModel):
    r"""Top request paths of cloud functions and agents.

    """

    def __init__(self):
        r"""
        :param _Path: <p>Request path.</p>
        :type Path: str
        :param _Calls: <p>Number of calls.</p>
        :type Calls: int
        """
        self._Path = None
        self._Calls = None

    @property
    def Path(self):
        r"""<p>Request path.</p>
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Calls(self):
        r"""<p>Number of calls.</p>
        :rtype: int
        """
        return self._Calls

    @Calls.setter
    def Calls(self, Calls):
        self._Calls = Calls


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._Calls = params.get("Calls")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountData(AbstractModel):
    r"""Response body of cloud function and Agent request counts aggregated by project

    """

    def __init__(self):
        r"""
        :param _Site: <p>Site region. Valid values: mainland and intl.</p>
        :type Site: str
        :param _Scope: <p>Query scope.</p>
        :type Scope: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountScope`
        :param _StartTime: <p>Aligned query start UTC timestamp in milliseconds.</p>
        :type StartTime: int
        :param _EndTime: <p>Aligned query end UTC timestamp in milliseconds.</p>
        :type EndTime: int
        :param _Items: <p>List of projects sorted by request count in descending order, with a maximum of 1,000 entries.</p>
        :type Items: list of CloudFunctionProjectRequestCountItem
        """
        self._Site = None
        self._Scope = None
        self._StartTime = None
        self._EndTime = None
        self._Items = None

    @property
    def Site(self):
        r"""<p>Site region. Valid values: mainland and intl.</p>
        :rtype: str
        """
        return self._Site

    @Site.setter
    def Site(self, Site):
        self._Site = Site

    @property
    def Scope(self):
        r"""<p>Query scope.</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountScope`
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def StartTime(self):
        r"""<p>Aligned query start UTC timestamp in milliseconds.</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>Aligned query end UTC timestamp in milliseconds.</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Items(self):
        r"""<p>List of projects sorted by request count in descending order, with a maximum of 1,000 entries.</p>
        :rtype: list of CloudFunctionProjectRequestCountItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Site = params.get("Site")
        if params.get("Scope") is not None:
            self._Scope = CloudFunctionProjectRequestCountScope()
            self._Scope._deserialize(params.get("Scope"))
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = CloudFunctionProjectRequestCountItem()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountItem(AbstractModel):
    r"""Aggregated number of cloud function and Agent requests for a single project.

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _RequestCount: <p>Total number of requests within the time range.</p>
        :type RequestCount: int
        """
        self._ProjectId = None
        self._RequestCount = None

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestCount(self):
        r"""<p>Total number of requests within the time range.</p>
        :rtype: int
        """
        return self._RequestCount

    @RequestCount.setter
    def RequestCount(self, RequestCount):
        self._RequestCount = RequestCount


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._RequestCount = params.get("RequestCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionProjectRequestCountScope(AbstractModel):
    r"""Scope for querying the number of cloud function and Agent requests aggregated by project

    """

    def __init__(self):
        r"""
        :param _AppId: <p>Account AppId</p>
        :type AppId: str
        :param _ZoneId: <p>Site ID</p>
        :type ZoneId: str
        :param _ProjectType: <p>Project type: cloud_function or agent</p>
        :type ProjectType: str
        """
        self._AppId = None
        self._ZoneId = None
        self._ProjectType = None

    @property
    def AppId(self):
        r"""<p>Account AppId</p>
        :rtype: str
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ZoneId(self):
        r"""<p>Site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectType(self):
        r"""<p>Project type: cloud_function or agent</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType


    def _deserialize(self, params):
        self._AppId = params.get("AppId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectType = params.get("ProjectType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionRequestCountPoint(AbstractModel):
    r"""Time series point of cloud function and Agent requests

    """

    def __init__(self):
        r"""
        :param _Ts: <p>Bucket start UTC timestamp in milliseconds</p>
        :type Ts: int
        :param _Value: <p>Number of calls</p>
        :type Value: int
        """
        self._Ts = None
        self._Value = None

    @property
    def Ts(self):
        r"""<p>Bucket start UTC timestamp in milliseconds</p>
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Value(self):
        r"""<p>Number of calls</p>
        :rtype: int
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CloudFunctionStatusCodePoint(AbstractModel):
    r"""Time series points of status code distribution at the cloud function and Agent application layer

    """

    def __init__(self):
        r"""
        :param _Ts: <p>Bucket start UTC timestamp in milliseconds</p>
        :type Ts: int
        :param _Code2xx: <p>Number of 2xx responses</p>
        :type Code2xx: int
        :param _Code3xx: <p>Number of 3xx responses</p>
        :type Code3xx: int
        :param _Code4xx: <p>Number of 4xx responses</p>
        :type Code4xx: int
        :param _Code5xx: <p>Number of 5xx responses</p>
        :type Code5xx: int
        """
        self._Ts = None
        self._Code2xx = None
        self._Code3xx = None
        self._Code4xx = None
        self._Code5xx = None

    @property
    def Ts(self):
        r"""<p>Bucket start UTC timestamp in milliseconds</p>
        :rtype: int
        """
        return self._Ts

    @Ts.setter
    def Ts(self, Ts):
        self._Ts = Ts

    @property
    def Code2xx(self):
        r"""<p>Number of 2xx responses</p>
        :rtype: int
        """
        return self._Code2xx

    @Code2xx.setter
    def Code2xx(self, Code2xx):
        self._Code2xx = Code2xx

    @property
    def Code3xx(self):
        r"""<p>Number of 3xx responses</p>
        :rtype: int
        """
        return self._Code3xx

    @Code3xx.setter
    def Code3xx(self, Code3xx):
        self._Code3xx = Code3xx

    @property
    def Code4xx(self):
        r"""<p>Number of 4xx responses</p>
        :rtype: int
        """
        return self._Code4xx

    @Code4xx.setter
    def Code4xx(self, Code4xx):
        self._Code4xx = Code4xx

    @property
    def Code5xx(self):
        r"""<p>Number of 5xx responses</p>
        :rtype: int
        """
        return self._Code5xx

    @Code5xx.setter
    def Code5xx(self, Code5xx):
        self._Code5xx = Code5xx


    def _deserialize(self, params):
        self._Ts = params.get("Ts")
        self._Code2xx = params.get("Code2xx")
        self._Code3xx = params.get("Code3xx")
        self._Code4xx = params.get("Code4xx")
        self._Code5xx = params.get("Code5xx")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CosCredentials(AbstractModel):
    r"""COS temporary key

    """

    def __init__(self):
        r"""
        :param _TmpSecretId: <p>Temporary SecretId</p>
        :type TmpSecretId: str
        :param _TmpSecretKey: <p>Temporary SecretKey</p>
        :type TmpSecretKey: str
        :param _Token: <p>Temporary Token</p>
        :type Token: str
        """
        self._TmpSecretId = None
        self._TmpSecretKey = None
        self._Token = None

    @property
    def TmpSecretId(self):
        r"""<p>Temporary SecretId</p>
        :rtype: str
        """
        return self._TmpSecretId

    @TmpSecretId.setter
    def TmpSecretId(self, TmpSecretId):
        self._TmpSecretId = TmpSecretId

    @property
    def TmpSecretKey(self):
        r"""<p>Temporary SecretKey</p>
        :rtype: str
        """
        return self._TmpSecretKey

    @TmpSecretKey.setter
    def TmpSecretKey(self, TmpSecretKey):
        self._TmpSecretKey = TmpSecretKey

    @property
    def Token(self):
        r"""<p>Temporary Token</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token


    def _deserialize(self, params):
        self._TmpSecretId = params.get("TmpSecretId")
        self._TmpSecretKey = params.get("TmpSecretKey")
        self._Token = params.get("Token")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDatabaseRequest(AbstractModel):
    r"""CreateDatabase request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID. It must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _Name: <p>Database name. It must be 1–31 characters long, start with a lowercase letter, and contain only lowercase letters, digits, or underscores. Reserved words are not allowed.</p><p>Database name. It can contain up to 31 characters and must match ^[a-z][a-z0-9_]{0,30}$. Reserved words are not allowed.</p>
        :type Name: str
        :param _DatabaseRegion: <p>Database region: ap-guangzhou or ap-singapore. It cannot be replaced by the common parameter Region.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore.</p>
        :type DatabaseRegion: str
        :param _ProjectId: <p>ID of the project to bind. If omitted, no project is bound.</p><p>Project ID. If not specified, no project is bound. If specified, the project is bound after the database becomes READY, and the alias defaults to Name.</p>
        :type ProjectId: str
        :param _Alias: <p>Binding alias. It takes effect only when ProjectId is specified. Default value: Name. It must be unique within the same project.</p><p>It takes effect only when ProjectId is also specified. Default value: Name. It must match ^[A-Za-z][A-Za-z0-9_]{0,62}$ and be unique within the same project.</p>
        :type Alias: str
        :param _DisplayName: <p>Display name. It can contain up to 128 characters. Default value: Name.</p><p>Display name. It can contain up to 128 characters. Default value: Name.</p>
        :type DisplayName: str
        """
        self._ZoneId = None
        self._Name = None
        self._DatabaseRegion = None
        self._ProjectId = None
        self._Alias = None
        self._DisplayName = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID. It must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>Database name. It must be 1–31 characters long, start with a lowercase letter, and contain only lowercase letters, digits, or underscores. Reserved words are not allowed.</p><p>Database name. It can contain up to 31 characters and must match ^[a-z][a-z0-9_]{0,30}$. Reserved words are not allowed.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DatabaseRegion(self):
        r"""<p>Database region: ap-guangzhou or ap-singapore. It cannot be replaced by the common parameter Region.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore.</p>
        :rtype: str
        """
        return self._DatabaseRegion

    @DatabaseRegion.setter
    def DatabaseRegion(self, DatabaseRegion):
        self._DatabaseRegion = DatabaseRegion

    @property
    def ProjectId(self):
        r"""<p>ID of the project to bind. If omitted, no project is bound.</p><p>Project ID. If not specified, no project is bound. If specified, the project is bound after the database becomes READY, and the alias defaults to Name.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Binding alias. It takes effect only when ProjectId is specified. Default value: Name. It must be unique within the same project.</p><p>It takes effect only when ProjectId is also specified. Default value: Name. It must match ^[A-Za-z][A-Za-z0-9_]{0,62}$ and be unique within the same project.</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def DisplayName(self):
        r"""<p>Display name. It can contain up to 128 characters. Default value: Name.</p><p>Display name. It can contain up to 128 characters. Default value: Name.</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._DatabaseRegion = params.get("DatabaseRegion")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._DisplayName = params.get("DisplayName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDatabaseResponse(AbstractModel):
    r"""CreateDatabase response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>ID of the platform-hosted PostgreSQL database, consisting of "makers-" plus 8 lowercase letters or digits.</p>
        :type DatabaseId: str
        :param _Name: <p>Database name.</p><p>Database name</p>
        :type Name: str
        :param _DisplayName: <p>Display name of the database.</p><p>Display name</p>
        :type DisplayName: str
        :param _Plan: <p>Active plan based on which the quota is calculated.</p><p>Plan derived from the site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :type Plan: str
        :param _Region: <p>Region where the database resides, not the region for public request access.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the public parameter Region.</p>
        :type Region: str
        :param _ZoneId: <p>Workspace to which the database belongs.</p><p>Site to which the database belongs</p>
        :type ZoneId: str
        :param _Status: <p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p><p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED</p>
        :type Status: str
        :param _FailureCode: <p>Error code for database creation failure, for example, ProvisionFailed. It is null when the operation succeeds.</p><p>Error code. It is empty when the operation succeeds</p>
        :type FailureCode: str
        :param _StorageOverLimit: <p>Indicates whether the database is set to read-only due to storage exceeding the limit. It is false when the read fails.</p><p>It is true when the storage reaches the quota and the database has been set to read-only. It is false when the query fails.</p>
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API hostname. It is not returned when unavailable.</p><p>Data API hostname. It is not returned when the region is unknown.</p>
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API URL. It is not returned when unavailable.</p><p>Data API URL, https://{DataApiHost}/rest/v1. It is not returned when the region is unknown.</p>
        :type DataApiUrl: str
        :param _PublishableKey: <p>Public Data API key, starting with pk_. It is not returned when unavailable.</p><p>Public Data API key, starting with pk_. It is not returned when it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :type PublishableKey: str
        :param _CreatedOn: <p>Creation time.</p><p>Creation time, in ISO 8601 format.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Last modification time.</p><p>Last modification time, in ISO 8601 format.</p>
        :type ModifiedOn: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>ID of the platform-hosted PostgreSQL database, consisting of "makers-" plus 8 lowercase letters or digits.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>Database name.</p><p>Database name</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>Display name of the database.</p><p>Display name</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>Active plan based on which the quota is calculated.</p><p>Plan derived from the site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>Region where the database resides, not the region for public request access.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the public parameter Region.</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>Workspace to which the database belongs.</p><p>Site to which the database belongs</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p><p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>Error code for database creation failure, for example, ProvisionFailed. It is null when the operation succeeds.</p><p>Error code. It is empty when the operation succeeds</p>
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>Indicates whether the database is set to read-only due to storage exceeding the limit. It is false when the read fails.</p><p>It is true when the storage reaches the quota and the database has been set to read-only. It is false when the query fails.</p>
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API hostname. It is not returned when unavailable.</p><p>Data API hostname. It is not returned when the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API URL. It is not returned when unavailable.</p><p>Data API URL, https://{DataApiHost}/rest/v1. It is not returned when the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Public Data API key, starting with pk_. It is not returned when unavailable.</p><p>Public Data API key, starting with pk_. It is not returned when it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p><p>Creation time, in ISO 8601 format.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Last modification time.</p><p>Last modification time, in ISO 8601 format.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._RequestId = params.get("RequestId")


class CreateDeploymentRequest(AbstractModel):
    r"""CreateDeployment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _ViaMeta: <p>Trigger source. Valid values: Github, ReDeploy, Api, Webhook, Upload, Coding, Gitee, and Gitlab.</p>
        :type ViaMeta: str
        :param _Env: <p>Environment slug. Valid values: Production, Preview, or a custom environment.</p>
        :type Env: str
        :param _Provider: <p>Code source. Pass in Upload for uploaded artifacts.</p>
        :type Provider: str
        :param _DistType: <p>Artifact type. Valid values: Zip and Folder.</p>
        :type DistType: str
        :param _TempBucketPath: <p>Object path of the uploaded artifact in the temporary bucket.</p>
        :type TempBucketPath: str
        :param _RepoBranch: <p>Build branch.</p>
        :type RepoBranch: str
        :param _RepoCommitHash: <p>Commit hash.</p>
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>Commit message.</p>
        :type RepoCommitMsg: str
        :param _BuildFrom: <p>Build source.</p>
        :type BuildFrom: str
        :param _TemplateId: <p>Template ID.</p>
        :type TemplateId: str
        :param _CiSpec: <p>Build specifications. Currently, the server still reads from edgeone.json. This field is reserved for now.</p>
        :type CiSpec: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._ViaMeta = None
        self._Env = None
        self._Provider = None
        self._DistType = None
        self._TempBucketPath = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._BuildFrom = None
        self._TemplateId = None
        self._CiSpec = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ViaMeta(self):
        r"""<p>Trigger source. Valid values: Github, ReDeploy, Api, Webhook, Upload, Coding, Gitee, and Gitlab.</p>
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>Environment slug. Valid values: Production, Preview, or a custom environment.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Provider(self):
        r"""<p>Code source. Pass in Upload for uploaded artifacts.</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def DistType(self):
        r"""<p>Artifact type. Valid values: Zip and Folder.</p>
        :rtype: str
        """
        return self._DistType

    @DistType.setter
    def DistType(self, DistType):
        self._DistType = DistType

    @property
    def TempBucketPath(self):
        r"""<p>Object path of the uploaded artifact in the temporary bucket.</p>
        :rtype: str
        """
        return self._TempBucketPath

    @TempBucketPath.setter
    def TempBucketPath(self, TempBucketPath):
        self._TempBucketPath = TempBucketPath

    @property
    def RepoBranch(self):
        r"""<p>Build branch.</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>Commit hash.</p>
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>Commit message.</p>
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def BuildFrom(self):
        r"""<p>Build source.</p>
        :rtype: str
        """
        return self._BuildFrom

    @BuildFrom.setter
    def BuildFrom(self, BuildFrom):
        self._BuildFrom = BuildFrom

    @property
    def TemplateId(self):
        r"""<p>Template ID.</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def CiSpec(self):
        r"""<p>Build specifications. Currently, the server still reads from edgeone.json. This field is reserved for now.</p>
        :rtype: str
        """
        return self._CiSpec

    @CiSpec.setter
    def CiSpec(self, CiSpec):
        self._CiSpec = CiSpec


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._Provider = params.get("Provider")
        self._DistType = params.get("DistType")
        self._TempBucketPath = params.get("TempBucketPath")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._BuildFrom = params.get("BuildFrom")
        self._TemplateId = params.get("TemplateId")
        self._CiSpec = params.get("CiSpec")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateDeploymentResponse(AbstractModel):
    r"""CreateDeployment response structure.

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>Deployment ID.</p>
        :type DeploymentId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>Deployment ID.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class CreateEnvironmentRequest(AbstractModel):
    r"""CreateEnvironment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Name: <p>Environment name, 2–32 characters</p>
        :type Name: str
        :param _Slug: <p>Environment identifier, 2–32 characters. Only letters, digits, and hyphens are supported, and it must start and end with a letter or digit. It is unique within a project (case-insensitive). If not passed, it is automatically generated from Name.</p>
        :type Slug: str
        :param _Branches: <p>List of associated Git branch rules. glob wildcards are supported, and each rule can contain up to 255 characters. Branch rules cannot overlap with those of other environments in the project. If not passed, it is empty by default.</p>
        :type Branches: list of str
        :param _AutoDeploy: <p>Whether to automatically deploy when a push is made to the associated branch. Default value: false.</p>
        :type AutoDeploy: bool
        :param _EnvVars: <p>Environment-specific environment variables. After creation, the scope is fixed to the current environment.</p>
        :type EnvVars: list of EnvironmentVariableInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Name = None
        self._Slug = None
        self._Branches = None
        self._AutoDeploy = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>Environment name, 2–32 characters</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Slug(self):
        r"""<p>Environment identifier, 2–32 characters. Only letters, digits, and hyphens are supported, and it must start and end with a letter or digit. It is unique within a project (case-insensitive). If not passed, it is automatically generated from Name.</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Branches(self):
        r"""<p>List of associated Git branch rules. glob wildcards are supported, and each rule can contain up to 255 characters. Branch rules cannot overlap with those of other environments in the project. If not passed, it is empty by default.</p>
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>Whether to automatically deploy when a push is made to the associated branch. Default value: false.</p>
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def EnvVars(self):
        r"""<p>Environment-specific environment variables. After creation, the scope is fixed to the current environment.</p>
        :rtype: list of EnvironmentVariableInput
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._Slug = params.get("Slug")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentVariableInput()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEnvironmentResponse(AbstractModel):
    r"""CreateEnvironment response structure.

    """

    def __init__(self):
        r"""
        :param _Slug: <p>ID of the created environment.</p>
        :type Slug: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Slug = None
        self._RequestId = None

    @property
    def Slug(self):
        r"""<p>ID of the created environment.</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Slug = params.get("Slug")
        self._RequestId = params.get("RequestId")


class CreateEventSubscriptionsRequest(AbstractModel):
    r"""CreateEventSubscriptions request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _EventTypes: <p>List of subscribed event types, at least 1. Valid values: deployment.created (deployment created), deployment.building (deployment building), deployment.succeeded (deployment succeeded), deployment.failed (deployment failed), deployment.promoted (deployment promoted), project.created (project created), project.deleted (project deleted), project.updated (project updated), domain.added (domain added), domain.verified (domain verified), domain.ssl.issued (domain SSL certificate issued)</p>
        :type EventTypes: list of str
        :param _NotificationType: <p>Notification method. Valid values: webhook (Webhook push) and internal (internal message)</p>
        :type NotificationType: str
        :param _ProjectIds: <p>List of subscribed project IDs, with a length of 6 to 64 for each ID. If not passed, all projects under the site are subscribed (including projects created later)</p>
        :type ProjectIds: list of str
        :param _TargetUrl: <p>Webhook push URL. It must start with http:// or https:// and can contain up to 500 characters. Required when NotificationType is webhook.</p>
        :type TargetUrl: str
        :param _WebhookToken: <p>Webhook authentication Token, with a length of 8 to 128. It is carried during push for the receiver to verify the source. If not passed, it is automatically generated and returned in the output parameters.</p>
        :type WebhookToken: str
        :param _IsActive: <p>Whether to enable the subscription. Default value: true.</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._EventTypes = None
        self._NotificationType = None
        self._ProjectIds = None
        self._TargetUrl = None
        self._WebhookToken = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def EventTypes(self):
        r"""<p>List of subscribed event types, at least 1. Valid values: deployment.created (deployment created), deployment.building (deployment building), deployment.succeeded (deployment succeeded), deployment.failed (deployment failed), deployment.promoted (deployment promoted), project.created (project created), project.deleted (project deleted), project.updated (project updated), domain.added (domain added), domain.verified (domain verified), domain.ssl.issued (domain SSL certificate issued)</p>
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def NotificationType(self):
        r"""<p>Notification method. Valid values: webhook (Webhook push) and internal (internal message)</p>
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def ProjectIds(self):
        r"""<p>List of subscribed project IDs, with a length of 6 to 64 for each ID. If not passed, all projects under the site are subscribed (including projects created later)</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def TargetUrl(self):
        r"""<p>Webhook push URL. It must start with http:// or https:// and can contain up to 500 characters. Required when NotificationType is webhook.</p>
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def WebhookToken(self):
        r"""<p>Webhook authentication Token, with a length of 8 to 128. It is carried during push for the receiver to verify the source. If not passed, it is automatically generated and returned in the output parameters.</p>
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def IsActive(self):
        r"""<p>Whether to enable the subscription. Default value: true.</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._EventTypes = params.get("EventTypes")
        self._NotificationType = params.get("NotificationType")
        self._ProjectIds = params.get("ProjectIds")
        self._TargetUrl = params.get("TargetUrl")
        self._WebhookToken = params.get("WebhookToken")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEventSubscriptionsResponse(AbstractModel):
    r"""CreateEventSubscriptions response structure.

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>Subscription ID.</p>
        :type SubscriptionId: str
        :param _WebhookToken: <p>Webhook authentication Token. Keep it safe, as it will not be returned by query APIs.</p>
        :type WebhookToken: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SubscriptionId = None
        self._WebhookToken = None
        self._RequestId = None

    @property
    def SubscriptionId(self):
        r"""<p>Subscription ID.</p>
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def WebhookToken(self):
        r"""<p>Webhook authentication Token. Keep it safe, as it will not be returned by query APIs.</p>
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._WebhookToken = params.get("WebhookToken")
        self._RequestId = params.get("RequestId")


class CreateKVNamespaceRequest(AbstractModel):
    r"""CreateKVNamespace request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _Name: <p>Namespace name. It must contain 1 to 50 ASCII letters, digits, underscores, or hyphens. Hyphens cannot be at the beginning or end, or appear consecutively.</p>
        :type Name: str
        """
        self._ZoneId = None
        self._Name = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>Namespace name. It must contain 1 to 50 ASCII letters, digits, underscores, or hyphens. Hyphens cannot be at the beginning or end, or appear consecutively.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateKVNamespaceResponse(AbstractModel):
    r"""CreateKVNamespace response structure.

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>ID of the newly created namespace</p>
        :type NamespaceId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._NamespaceId = None
        self._RequestId = None

    @property
    def NamespaceId(self):
        r"""<p>ID of the newly created namespace</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._RequestId = params.get("RequestId")


class CreateProjectRequest(AbstractModel):
    r"""CreateProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _Name: <p>Project name.</p>
        :type Name: str
        :param _Channel: <p>Creation source. Valid values: Template, Custom, CLI, and Guest.</p>
        :type Channel: str
        :param _Provider: <p>Code source. Valid values: Upload, Github, Gitee, Gitlab, and Coding.</p>
        :type Provider: str
        :param _Source: <p>Access party identifier.</p>
        :type Source: str
        :param _Area: <p>Acceleration region. Valid values: mainland, overseas, and global.</p>
        :type Area: str
        :param _NodeJsVersion: <p>Node.js version. Valid values: 14.21.3, 16.20.2, 18.20.4, 20.18.0, 22.11.0, 22.17.1, 22.21.1, 24.5.0, 24.11.0, and 24.18.0.</p>
        :type NodeJsVersion: str
        :param _RootDir: <p>Project root directory.</p>
        :type RootDir: str
        :param _OutputDir: <p>Build artifact directory.</p>
        :type OutputDir: str
        :param _BuildCmd: <p>Build command.</p>
        :type BuildCmd: str
        :param _InstallCmd: <p>Install command.</p>
        :type InstallCmd: str
        :param _Framework: <p>Framework.</p>
        :type Framework: str
        :param _TemplateId: <p>Template ID.</p>
        :type TemplateId: str
        :param _RepoUrl: <p>Repository URL.</p>
        :type RepoUrl: str
        :param _RepoOwner: <p>Repository owner.</p>
        :type RepoOwner: str
        :param _RepoName: <p>Repository name.</p>
        :type RepoName: str
        :param _RepoBranch: <p>Production branch.</p>
        :type RepoBranch: str
        :param _EnvVars: <p>Initial environment variables.</p>
        :type EnvVars: list of EnvVar
        :param _Namespace: <p>Coding namespace. Used when Provider is Coding.</p>
        :type Namespace: str
        :param _CodingProjectId: <p>Coding project ID. Used when Provider is Coding.</p>
        :type CodingProjectId: int
        :param _BuildMachine: <p>Build specifications.</p><p>Valid values:</p><ul><li>standard: 4C6G, the default specification, available for all plans.</li><li>enhanced: 8C14G, available for Pro plan and above. If declared in a lower-tier plan, it will be processed as standard and a prompt to upgrade will be issued.</li></ul>
        :type BuildMachine: str
        """
        self._ZoneId = None
        self._Name = None
        self._Channel = None
        self._Provider = None
        self._Source = None
        self._Area = None
        self._NodeJsVersion = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._TemplateId = None
        self._RepoUrl = None
        self._RepoOwner = None
        self._RepoName = None
        self._RepoBranch = None
        self._EnvVars = None
        self._Namespace = None
        self._CodingProjectId = None
        self._BuildMachine = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>Project name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Channel(self):
        r"""<p>Creation source. Valid values: Template, Custom, CLI, and Guest.</p>
        :rtype: str
        """
        return self._Channel

    @Channel.setter
    def Channel(self, Channel):
        self._Channel = Channel

    @property
    def Provider(self):
        r"""<p>Code source. Valid values: Upload, Github, Gitee, Gitlab, and Coding.</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def Source(self):
        r"""<p>Access party identifier.</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Area(self):
        r"""<p>Acceleration region. Valid values: mainland, overseas, and global.</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def NodeJsVersion(self):
        r"""<p>Node.js version. Valid values: 14.21.3, 16.20.2, 18.20.4, 20.18.0, 22.11.0, 22.17.1, 22.21.1, 24.5.0, 24.11.0, and 24.18.0.</p>
        :rtype: str
        """
        return self._NodeJsVersion

    @NodeJsVersion.setter
    def NodeJsVersion(self, NodeJsVersion):
        self._NodeJsVersion = NodeJsVersion

    @property
    def RootDir(self):
        r"""<p>Project root directory.</p>
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>Build artifact directory.</p>
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>Build command.</p>
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>Install command.</p>
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>Framework.</p>
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def TemplateId(self):
        r"""<p>Template ID.</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def RepoUrl(self):
        r"""<p>Repository URL.</p>
        :rtype: str
        """
        return self._RepoUrl

    @RepoUrl.setter
    def RepoUrl(self, RepoUrl):
        self._RepoUrl = RepoUrl

    @property
    def RepoOwner(self):
        r"""<p>Repository owner.</p>
        :rtype: str
        """
        return self._RepoOwner

    @RepoOwner.setter
    def RepoOwner(self, RepoOwner):
        self._RepoOwner = RepoOwner

    @property
    def RepoName(self):
        r"""<p>Repository name.</p>
        :rtype: str
        """
        return self._RepoName

    @RepoName.setter
    def RepoName(self, RepoName):
        self._RepoName = RepoName

    @property
    def RepoBranch(self):
        r"""<p>Production branch.</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def EnvVars(self):
        r"""<p>Initial environment variables.</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def Namespace(self):
        r"""<p>Coding namespace. Used when Provider is Coding.</p>
        :rtype: str
        """
        return self._Namespace

    @Namespace.setter
    def Namespace(self, Namespace):
        self._Namespace = Namespace

    @property
    def CodingProjectId(self):
        r"""<p>Coding project ID. Used when Provider is Coding.</p>
        :rtype: int
        """
        return self._CodingProjectId

    @CodingProjectId.setter
    def CodingProjectId(self, CodingProjectId):
        self._CodingProjectId = CodingProjectId

    @property
    def BuildMachine(self):
        r"""<p>Build specifications.</p><p>Valid values:</p><ul><li>standard: 4C6G, the default specification, available for all plans.</li><li>enhanced: 8C14G, available for Pro plan and above. If declared in a lower-tier plan, it will be processed as standard and a prompt to upgrade will be issued.</li></ul>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._Channel = params.get("Channel")
        self._Provider = params.get("Provider")
        self._Source = params.get("Source")
        self._Area = params.get("Area")
        self._NodeJsVersion = params.get("NodeJsVersion")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._TemplateId = params.get("TemplateId")
        self._RepoUrl = params.get("RepoUrl")
        self._RepoOwner = params.get("RepoOwner")
        self._RepoName = params.get("RepoName")
        self._RepoBranch = params.get("RepoBranch")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._Namespace = params.get("Namespace")
        self._CodingProjectId = params.get("CodingProjectId")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProjectResponse(AbstractModel):
    r"""CreateProject response structure.

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ProjectId = None
        self._RequestId = None

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._RequestId = params.get("RequestId")


class CreateTenantTokenRequest(AbstractModel):
    r"""CreateTenantToken request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _Name: <p>Token name, 1 to 128 characters.</p>
        :type Name: str
        :param _TenantId: <p>Tenant ID, up to 64 characters. A sub-token can only access projects created with the same TenantId.</p>
        :type TenantId: str
        :param _Expired: <p>Validity period, starting from the time of issuance.</p><p>Value range: [10, 315360000]</p><p>Unit: second</p>
        :type Expired: int
        """
        self._ZoneId = None
        self._Name = None
        self._TenantId = None
        self._Expired = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Name(self):
        r"""<p>Token name, 1 to 128 characters.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TenantId(self):
        r"""<p>Tenant ID, up to 64 characters. A sub-token can only access projects created with the same TenantId.</p>
        :rtype: str
        """
        return self._TenantId

    @TenantId.setter
    def TenantId(self, TenantId):
        self._TenantId = TenantId

    @property
    def Expired(self):
        r"""<p>Validity period, starting from the time of issuance.</p><p>Value range: [10, 315360000]</p><p>Unit: second</p>
        :rtype: int
        """
        return self._Expired

    @Expired.setter
    def Expired(self, Expired):
        self._Expired = Expired


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Name = params.get("Name")
        self._TenantId = params.get("TenantId")
        self._Expired = params.get("Expired")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateTenantTokenResponse(AbstractModel):
    r"""CreateTenantToken response structure.

    """

    def __init__(self):
        r"""
        :param _TokenData: <p>Issued sub-token</p>
        :type TokenData: :class:`tencentcloud.makers.v20261113.models.TenantTokenData`
        :param _AppId: <p>Account AppId</p>
        :type AppId: int
        :param _Uin: <p>Root account Uin</p>
        :type Uin: str
        :param _SubAccountUin: <p>Caller sub-account Uin</p>
        :type SubAccountUin: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TokenData = None
        self._AppId = None
        self._Uin = None
        self._SubAccountUin = None
        self._RequestId = None

    @property
    def TokenData(self):
        r"""<p>Issued sub-token</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.TenantTokenData`
        """
        return self._TokenData

    @TokenData.setter
    def TokenData(self, TokenData):
        self._TokenData = TokenData

    @property
    def AppId(self):
        r"""<p>Account AppId</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def Uin(self):
        r"""<p>Root account Uin</p>
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def SubAccountUin(self):
        r"""<p>Caller sub-account Uin</p>
        :rtype: str
        """
        return self._SubAccountUin

    @SubAccountUin.setter
    def SubAccountUin(self, SubAccountUin):
        self._SubAccountUin = SubAccountUin

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("TokenData") is not None:
            self._TokenData = TenantTokenData()
            self._TokenData._deserialize(params.get("TokenData"))
        self._AppId = params.get("AppId")
        self._Uin = params.get("Uin")
        self._SubAccountUin = params.get("SubAccountUin")
        self._RequestId = params.get("RequestId")


class CreateZoneCustomDomainRequest(AbstractModel):
    r"""CreateZoneCustomDomain request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Zone ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Domain: <p>Custom domain name.</p>
        :type Domain: str
        :param _Env: <p>Environment slug. If not specified, it is determined by the backend.</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Domain = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Zone ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Domain(self):
        r"""<p>Custom domain name.</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>Environment slug. If not specified, it is determined by the backend.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateZoneCustomDomainResponse(AbstractModel):
    r"""CreateZoneCustomDomain response structure.

    """

    def __init__(self):
        r"""
        :param _Domain: <p>Domain name</p>
        :type Domain: str
        :param _Id: <p>Domain name configuration ID</p>
        :type Id: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Domain = None
        self._Id = None
        self._RequestId = None

    @property
    def Domain(self):
        r"""<p>Domain name</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Id(self):
        r"""<p>Domain name configuration ID</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._Id = params.get("Id")
        self._RequestId = params.get("RequestId")


class CustomDomainInput(AbstractModel):
    r"""Domain item for binding a custom domain name

    """

    def __init__(self):
        r"""
        :param _Domain: <p>Domain name</p>
        :type Domain: str
        :param _CertificateId: <p>Certificate ID</p>
        :type CertificateId: str
        :param _Status: <p>Verification status. Valid values: Verify, Pass, and Fail.</p>
        :type Status: str
        :param _NoCertificate: <p>Whether to not apply for a certificate</p>
        :type NoCertificate: bool
        """
        self._Domain = None
        self._CertificateId = None
        self._Status = None
        self._NoCertificate = None

    @property
    def Domain(self):
        r"""<p>Domain name</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def CertificateId(self):
        r"""<p>Certificate ID</p>
        :rtype: str
        """
        return self._CertificateId

    @CertificateId.setter
    def CertificateId(self, CertificateId):
        self._CertificateId = CertificateId

    @property
    def Status(self):
        r"""<p>Verification status. Valid values: Verify, Pass, and Fail.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def NoCertificate(self):
        r"""<p>Whether to not apply for a certificate</p>
        :rtype: bool
        """
        return self._NoCertificate

    @NoCertificate.setter
    def NoCertificate(self, NoCertificate):
        self._NoCertificate = NoCertificate


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._CertificateId = params.get("CertificateId")
        self._Status = params.get("Status")
        self._NoCertificate = params.get("NoCertificate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CustomDomainItem(AbstractModel):
    r"""Custom domain name

    """

    def __init__(self):
        r"""
        :param _Domain: <p>Domain name</p>
        :type Domain: str
        """
        self._Domain = None

    @property
    def Domain(self):
        r"""<p>Domain name</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Database(AbstractModel):
    r"""Platform-managed PostgreSQL database

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database, in the format of "makers-" plus 8 lowercase letters or digits.</p>
        :type DatabaseId: str
        :param _Name: <p>Database name.</p>
        :type Name: str
        :param _DisplayName: <p>Display name.</p>
        :type DisplayName: str
        :param _Plan: <p>Plan derived by site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :type Plan: str
        :param _Region: <p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the common parameter Region.</p>
        :type Region: str
        :param _ZoneId: <p>Site to which the database belongs.</p>
        :type ZoneId: str
        :param _Status: <p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p>
        :type Status: str
        :param _FailureCode: <p>Failure code. Empty if the operation succeeds.</p>
        :type FailureCode: str
        :param _StorageOverLimit: <p>Whether the database is set to read-only when the storage quota is reached. If the query fails, this parameter is set to false.</p>
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API hostname. Not returned if the region is unknown.</p>
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API URL, in the format of https://{DataApiHost}/rest/v1. Not returned if the region is unknown.</p>
        :type DataApiUrl: str
        :param _PublishableKey: <p>Public Data API key, starting with pk_. Not returned if it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :type PublishableKey: str
        :param _CreatedOn: <p>Creation time in ISO 8601 format.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Last modified time in ISO 8601 format.</p>
        :type ModifiedOn: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database, in the format of "makers-" plus 8 lowercase letters or digits.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>Database name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>Display name.</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>Plan derived by site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the common parameter Region.</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>Site to which the database belongs.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>Failure code. Empty if the operation succeeds.</p>
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>Whether the database is set to read-only when the storage quota is reached. If the query fails, this parameter is set to false.</p>
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API hostname. Not returned if the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API URL, in the format of https://{DataApiHost}/rest/v1. Not returned if the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Public Data API key, starting with pk_. Not returned if it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>Creation time in ISO 8601 format.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Last modified time in ISO 8601 format.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseBinding(AbstractModel):
    r"""Projects bound to the database.

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>Binding record ID.</p>
        :type BindingId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Alias: <p>Environment variable prefix.</p>
        :type Alias: str
        :param _CreatedOn: <p>Binding time in ISO 8601 format.</p>
        :type CreatedOn: str
        """
        self._BindingId = None
        self._ProjectId = None
        self._Alias = None
        self._CreatedOn = None

    @property
    def BindingId(self):
        r"""<p>Binding record ID.</p>
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Environment variable prefix.</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def CreatedOn(self):
        r"""<p>Binding time in ISO 8601 format.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._CreatedOn = params.get("CreatedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseFilter(AbstractModel):
    r"""Database list filter criteria

    """

    def __init__(self):
        r"""
        :param _Name: <p>Database name prefix match. LIKE wildcards are escaped. Maximum length: 64.</p>
        :type Name: str
        :param _Status: <p>Exact match. Valid values: CREATING, READY, MIGRATING, DELETING, and FAILED. DELETED is not accepted.</p>
        :type Status: str
        :param _Region: <p>Exact match by database region. Valid values: ap-guangzhou and ap-singapore.</p>
        :type Region: str
        :param _ZoneId: <p>Exact match by site. Maximum length: 64.</p>
        :type ZoneId: str
        """
        self._Name = None
        self._Status = None
        self._Region = None
        self._ZoneId = None

    @property
    def Name(self):
        r"""<p>Database name prefix match. LIKE wildcards are escaped. Maximum length: 64.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""<p>Exact match. Valid values: CREATING, READY, MIGRATING, DELETING, and FAILED. DELETED is not accepted.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Region(self):
        r"""<p>Exact match by database region. Valid values: ap-guangzhou and ap-singapore.</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>Exact match by site. Maximum length: 64.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DatabaseTable(AbstractModel):
    r"""Table or view under public.

    """

    def __init__(self):
        r"""
        :param _Name: <p>Table name.</p>
        :type Name: str
        :param _Type: <p>BASE TABLE, VIEW, etc.</p>
        :type Type: str
        """
        self._Name = None
        self._Type = None

    @property
    def Name(self):
        r"""<p>Table name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>BASE TABLE, VIEW, etc.</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDatabaseRequest(AbstractModel):
    r"""DeleteDatabase request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID.</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDatabaseResponse(AbstractModel):
    r"""DeleteDatabase response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID</p>
        :type DatabaseId: str
        :param _Status: <p>DELETED if the operation is successful.</p><p>DELETED if the operation is successful.</p>
        :type Status: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Status = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Status(self):
        r"""<p>DELETED if the operation is successful.</p><p>DELETED if the operation is successful.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class DeleteEnvironmentRequest(AbstractModel):
    r"""DeleteEnvironment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Slug: <p>Identifier of the environment to delete (case-insensitive).</p>
        :type Slug: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Slug = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Slug(self):
        r"""<p>Identifier of the environment to delete (case-insensitive).</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Slug = params.get("Slug")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteEnvironmentResponse(AbstractModel):
    r"""DeleteEnvironment response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteEventSubscriptionsRequest(AbstractModel):
    r"""DeleteEventSubscriptions request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _SubscriptionIds: <p>List of subscription IDs to delete. Each item is a numeric string. A maximum of 100 items is allowed.</p>
        :type SubscriptionIds: list of str
        """
        self._ZoneId = None
        self._SubscriptionIds = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def SubscriptionIds(self):
        r"""<p>List of subscription IDs to delete. Each item is a numeric string. A maximum of 100 items is allowed.</p>
        :rtype: list of str
        """
        return self._SubscriptionIds

    @SubscriptionIds.setter
    def SubscriptionIds(self, SubscriptionIds):
        self._SubscriptionIds = SubscriptionIds


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._SubscriptionIds = params.get("SubscriptionIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteEventSubscriptionsResponse(AbstractModel):
    r"""DeleteEventSubscriptions response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteKVNamespaceRequest(AbstractModel):
    r"""DeleteKVNamespace request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        """
        self._ZoneId = None
        self._NamespaceId = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteKVNamespaceResponse(AbstractModel):
    r"""DeleteKVNamespace response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteKVRecordRequest(AbstractModel):
    r"""DeleteKVRecord request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 text, 1–512 bytes. Spaces are retained. C0/C1 control characters (including DEL) or unpaired UTF-16 surrogates are not allowed.</p>
        :type Key: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 text, 1–512 bytes. Spaces are retained. C0/C1 control characters (including DEL) or unpaired UTF-16 surrogates are not allowed.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteKVRecordResponse(AbstractModel):
    r"""DeleteKVRecord response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeletePlatformMiddlewareRequest(AbstractModel):
    r"""DeletePlatformMiddleware request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeletePlatformMiddlewareResponse(AbstractModel):
    r"""DeletePlatformMiddleware response structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        :param _Published: <p>Middleware activation status. false indicates that the middleware is offline.</p>
        :type Published: bool
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ZoneId = None
        self._Published = None
        self._RequestId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Published(self):
        r"""<p>Middleware activation status. false indicates that the middleware is offline.</p>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Published = params.get("Published")
        self._RequestId = params.get("RequestId")


class DeleteProjectCustomDomainsRequest(AbstractModel):
    r"""DeleteProjectCustomDomains request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _CustomDomains: <p>Domain name to unbind.</p>
        :type CustomDomains: list of str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._CustomDomains = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def CustomDomains(self):
        r"""<p>Domain name to unbind.</p>
        :rtype: list of str
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._CustomDomains = params.get("CustomDomains")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectCustomDomainsResponse(AbstractModel):
    r"""DeleteProjectCustomDomains response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteProjectEnvsRequest(AbstractModel):
    r"""DeleteProjectEnvs request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _EnvVars: <p>Environment variables to delete. Pass the Key (or Id). Value is required but is not used for matching.</p>
        :type EnvVars: list of EnvVar
        """
        self._ZoneId = None
        self._ProjectId = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EnvVars(self):
        r"""<p>Environment variables to delete. Pass the Key (or Id). Value is required but is not used for matching.</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectEnvsResponse(AbstractModel):
    r"""DeleteProjectEnvs response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteProjectRequest(AbstractModel):
    r"""DeleteProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProjectResponse(AbstractModel):
    r"""DeleteProject response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteTokensRequest(AbstractModel):
    r"""DeleteTokens request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _TokenIds: <p>List of Token IDs to delete.</p>
        :type TokenIds: list of str
        :param _TenantId: <p>Tenant ID. If specified, all sub-tokens under this tenant will be invalidated.</p>
        :type TenantId: str
        """
        self._ZoneId = None
        self._TokenIds = None
        self._TenantId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def TokenIds(self):
        r"""<p>List of Token IDs to delete.</p>
        :rtype: list of str
        """
        return self._TokenIds

    @TokenIds.setter
    def TokenIds(self, TokenIds):
        self._TokenIds = TokenIds

    @property
    def TenantId(self):
        r"""<p>Tenant ID. If specified, all sub-tokens under this tenant will be invalidated.</p>
        :rtype: str
        """
        return self._TenantId

    @TenantId.setter
    def TenantId(self, TenantId):
        self._TenantId = TenantId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._TokenIds = params.get("TokenIds")
        self._TenantId = params.get("TenantId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteTokensResponse(AbstractModel):
    r"""DeleteTokens response structure.

    """

    def __init__(self):
        r"""
        :param _DeleteCount: <p>Number of deleted tokens.</p>
        :type DeleteCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DeleteCount = None
        self._RequestId = None

    @property
    def DeleteCount(self):
        r"""<p>Number of deleted tokens.</p>
        :rtype: int
        """
        return self._DeleteCount

    @DeleteCount.setter
    def DeleteCount(self, DeleteCount):
        self._DeleteCount = DeleteCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeleteCount = params.get("DeleteCount")
        self._RequestId = params.get("RequestId")


class Deployment(AbstractModel):
    r"""Deployment record

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>Deployment ID</p>
        :type DeploymentId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Status: <p>Success,Failed,Process,Invalid,Pending,Timeout,Cancelled</p>
        :type Status: str
        :param _OriginalStatus: <p>Original status of the deployment before removal</p>
        :type OriginalStatus: str
        :param _Code: <p>Build exit code. 0 indicates success.</p>
        :type Code: int
        :param _BuildCost: <p>Build duration in milliseconds.</p>
        :type BuildCost: str
        :param _ViaMeta: <p>Trigger source. Github, ReDeploy, Api, Coding, Gitee, Upload, Gitlab</p>
        :type ViaMeta: str
        :param _Env: <p>Environment slug.</p>
        :type Env: str
        :param _RepoBranch: <p>Branch.</p>
        :type RepoBranch: str
        :param _RepoCommitHash: <p>Commit hash.</p>
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>Commit message.</p>
        :type RepoCommitMsg: str
        :param _PreviewUrl: <p>Access URL of this deployment.</p>
        :type PreviewUrl: str
        :param _ProjectUrl: <p>Default domain URL of the project.</p>
        :type ProjectUrl: str
        :param _UsedInProd: <p>Indicates whether it is the current production version.</p>
        :type UsedInProd: bool
        :param _CoverUrl: <p>Cover URL.</p>
        :type CoverUrl: str
        :param _MetaData: <p>Route configuration, a JSON string.</p>
        :type MetaData: str
        :param _DplRepoUrl: <p>Repository URL used for this deployment.</p>
        :type DplRepoUrl: str
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Update time.</p>
        :type ModifiedOn: str
        """
        self._DeploymentId = None
        self._ProjectId = None
        self._Status = None
        self._OriginalStatus = None
        self._Code = None
        self._BuildCost = None
        self._ViaMeta = None
        self._Env = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._PreviewUrl = None
        self._ProjectUrl = None
        self._UsedInProd = None
        self._CoverUrl = None
        self._MetaData = None
        self._DplRepoUrl = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def DeploymentId(self):
        r"""<p>Deployment ID</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>Success,Failed,Process,Invalid,Pending,Timeout,Cancelled</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OriginalStatus(self):
        r"""<p>Original status of the deployment before removal</p>
        :rtype: str
        """
        return self._OriginalStatus

    @OriginalStatus.setter
    def OriginalStatus(self, OriginalStatus):
        self._OriginalStatus = OriginalStatus

    @property
    def Code(self):
        r"""<p>Build exit code. 0 indicates success.</p>
        :rtype: int
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def BuildCost(self):
        r"""<p>Build duration in milliseconds.</p>
        :rtype: str
        """
        return self._BuildCost

    @BuildCost.setter
    def BuildCost(self, BuildCost):
        self._BuildCost = BuildCost

    @property
    def ViaMeta(self):
        r"""<p>Trigger source. Github, ReDeploy, Api, Coding, Gitee, Upload, Gitlab</p>
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>Environment slug.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RepoBranch(self):
        r"""<p>Branch.</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>Commit hash.</p>
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>Commit message.</p>
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def PreviewUrl(self):
        r"""<p>Access URL of this deployment.</p>
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl

    @property
    def ProjectUrl(self):
        r"""<p>Default domain URL of the project.</p>
        :rtype: str
        """
        return self._ProjectUrl

    @ProjectUrl.setter
    def ProjectUrl(self, ProjectUrl):
        self._ProjectUrl = ProjectUrl

    @property
    def UsedInProd(self):
        r"""<p>Indicates whether it is the current production version.</p>
        :rtype: bool
        """
        return self._UsedInProd

    @UsedInProd.setter
    def UsedInProd(self, UsedInProd):
        self._UsedInProd = UsedInProd

    @property
    def CoverUrl(self):
        r"""<p>Cover URL.</p>
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def MetaData(self):
        r"""<p>Route configuration, a JSON string.</p>
        :rtype: str
        """
        return self._MetaData

    @MetaData.setter
    def MetaData(self, MetaData):
        self._MetaData = MetaData

    @property
    def DplRepoUrl(self):
        r"""<p>Repository URL used for this deployment.</p>
        :rtype: str
        """
        return self._DplRepoUrl

    @DplRepoUrl.setter
    def DplRepoUrl(self, DplRepoUrl):
        self._DplRepoUrl = DplRepoUrl

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Update time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        self._OriginalStatus = params.get("OriginalStatus")
        self._Code = params.get("Code")
        self._BuildCost = params.get("BuildCost")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._PreviewUrl = params.get("PreviewUrl")
        self._ProjectUrl = params.get("ProjectUrl")
        self._UsedInProd = params.get("UsedInProd")
        self._CoverUrl = params.get("CoverUrl")
        self._MetaData = params.get("MetaData")
        self._DplRepoUrl = params.get("DplRepoUrl")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeploymentFilter(AbstractModel):
    r"""Deployment list filter criteria

    """

    def __init__(self):
        r"""
        :param _Name: <p>Filter field. ProjectId, DeploymentId, Name, Status, StartTime, EndTime, RepoBranch</p>
        :type Name: str
        :param _Values: <p>Filter value</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>Filter field. ProjectId, DeploymentId, Name, Status, StartTime, EndTime, RepoBranch</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>Filter value</p>
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMetricsByZoneRequest(AbstractModel):
    r"""DescribeAgentMetricsByZone request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in Unix seconds. It is used together with EndTime. If not specified, TimeRange takes effect.</p>
        :type StartTime: int
        :param _EndTime: <p>End time in Unix seconds</p>
        :type EndTime: int
        :param _TimeRange: <p>Quick time range: 15min, 30min, 1hour, 6hour, 24hour, 3day, 7day, 14day, 30day. Default value: 24hour.</p>
        :type TimeRange: str
        :param _Environment: <p>Environment filter: all, production, preview. Default value: all.</p>
        :type Environment: str
        :param _Offset: <p>Page number, starting from 0. Skipped entries = Offset × Limit. This parameter applies only to Projects details.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of items per page (1–100, default: 10). This parameter applies only to Projects details.</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._TimeRange = None
        self._Environment = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in Unix seconds. It is used together with EndTime. If not specified, TimeRange takes effect.</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in Unix seconds</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def TimeRange(self):
        r"""<p>Quick time range: 15min, 30min, 1hour, 6hour, 24hour, 3day, 7day, 14day, 30day. Default value: 24hour.</p>
        :rtype: str
        """
        return self._TimeRange

    @TimeRange.setter
    def TimeRange(self, TimeRange):
        self._TimeRange = TimeRange

    @property
    def Environment(self):
        r"""<p>Environment filter: all, production, preview. Default value: all.</p>
        :rtype: str
        """
        return self._Environment

    @Environment.setter
    def Environment(self, Environment):
        self._Environment = Environment

    @property
    def Offset(self):
        r"""<p>Page number, starting from 0. Skipped entries = Offset × Limit. This parameter applies only to Projects details.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of items per page (1–100, default: 10). This parameter applies only to Projects details.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._TimeRange = params.get("TimeRange")
        self._Environment = params.get("Environment")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMetricsByZoneResponse(AbstractModel):
    r"""DescribeAgentMetricsByZone response structure.

    """

    def __init__(self):
        r"""
        :param _Overview: <p>Overview KPI metric list</p>
        :type Overview: list of AgentOverviewItem
        :param _Charts: <p>Time series chart list</p>
        :type Charts: list of AgentMetricChart
        :param _Total: <p>Total number of Agent projects under the site</p>
        :type Total: int
        :param _Projects: <p>Detailed list of the current page grouped by project</p>
        :type Projects: list of AgentZoneProjectMetric
        :param _HitLimit: <p>Indicates whether the APM single-return limit is reached</p>
        :type HitLimit: bool
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Overview = None
        self._Charts = None
        self._Total = None
        self._Projects = None
        self._HitLimit = None
        self._RequestId = None

    @property
    def Overview(self):
        r"""<p>Overview KPI metric list</p>
        :rtype: list of AgentOverviewItem
        """
        return self._Overview

    @Overview.setter
    def Overview(self, Overview):
        self._Overview = Overview

    @property
    def Charts(self):
        r"""<p>Time series chart list</p>
        :rtype: list of AgentMetricChart
        """
        return self._Charts

    @Charts.setter
    def Charts(self, Charts):
        self._Charts = Charts

    @property
    def Total(self):
        r"""<p>Total number of Agent projects under the site</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Projects(self):
        r"""<p>Detailed list of the current page grouped by project</p>
        :rtype: list of AgentZoneProjectMetric
        """
        return self._Projects

    @Projects.setter
    def Projects(self, Projects):
        self._Projects = Projects

    @property
    def HitLimit(self):
        r"""<p>Indicates whether the APM single-return limit is reached</p>
        :rtype: bool
        """
        return self._HitLimit

    @HitLimit.setter
    def HitLimit(self, HitLimit):
        self._HitLimit = HitLimit

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Overview") is not None:
            self._Overview = []
            for item in params.get("Overview"):
                obj = AgentOverviewItem()
                obj._deserialize(item)
                self._Overview.append(obj)
        if params.get("Charts") is not None:
            self._Charts = []
            for item in params.get("Charts"):
                obj = AgentMetricChart()
                obj._deserialize(item)
                self._Charts.append(obj)
        self._Total = params.get("Total")
        if params.get("Projects") is not None:
            self._Projects = []
            for item in params.get("Projects"):
                obj = AgentZoneProjectMetric()
                obj._deserialize(item)
                self._Projects.append(obj)
        self._HitLimit = params.get("HitLimit")
        self._RequestId = params.get("RequestId")


class DescribeBlobStatsRequest(AbstractModel):
    r"""DescribeBlobStats request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _Granularity: <p>Aggregation granularity. Valid values: 5min, 1hour, and 1day.</p>
        :type Granularity: str
        :param _StartTime: <p>UTC start time in the format of YYYY-MM-DD HH:mm:ss</p>
        :type StartTime: str
        :param _EndTime: <p>UTC end time in the format of YYYY-MM-DD HH:mm:ss</p>
        :type EndTime: str
        :param _ProjectId: <p>Project ID. If not specified, data is aggregated by site.</p>
        :type ProjectId: str
        :param _TimezoneOffset: <p>Timezone offset in minutes. Positive values indicate east of UTC. For example, the offset for UTC+8 is 480.</p>
        :type TimezoneOffset: int
        """
        self._ZoneId = None
        self._Granularity = None
        self._StartTime = None
        self._EndTime = None
        self._ProjectId = None
        self._TimezoneOffset = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Granularity(self):
        r"""<p>Aggregation granularity. Valid values: 5min, 1hour, and 1day.</p>
        :rtype: str
        """
        return self._Granularity

    @Granularity.setter
    def Granularity(self, Granularity):
        self._Granularity = Granularity

    @property
    def StartTime(self):
        r"""<p>UTC start time in the format of YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>UTC end time in the format of YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ProjectId(self):
        r"""<p>Project ID. If not specified, data is aggregated by site.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def TimezoneOffset(self):
        r"""<p>Timezone offset in minutes. Positive values indicate east of UTC. For example, the offset for UTC+8 is 480.</p>
        :rtype: int
        """
        return self._TimezoneOffset

    @TimezoneOffset.setter
    def TimezoneOffset(self, TimezoneOffset):
        self._TimezoneOffset = TimezoneOffset


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Granularity = params.get("Granularity")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ProjectId = params.get("ProjectId")
        self._TimezoneOffset = params.get("TimezoneOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBlobStatsResponse(AbstractModel):
    r"""DescribeBlobStats response structure.

    """

    def __init__(self):
        r"""
        :param _TimeSeries: <p>List of request and traffic time series.</p>
        :type TimeSeries: list of BlobTimeSeriesItem
        :param _Storage: <p>Storage capacity snapshot curve.</p>
        :type Storage: list of BlobStoragePoint
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TimeSeries = None
        self._Storage = None
        self._RequestId = None

    @property
    def TimeSeries(self):
        r"""<p>List of request and traffic time series.</p>
        :rtype: list of BlobTimeSeriesItem
        """
        return self._TimeSeries

    @TimeSeries.setter
    def TimeSeries(self, TimeSeries):
        self._TimeSeries = TimeSeries

    @property
    def Storage(self):
        r"""<p>Storage capacity snapshot curve.</p>
        :rtype: list of BlobStoragePoint
        """
        return self._Storage

    @Storage.setter
    def Storage(self, Storage):
        self._Storage = Storage

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("TimeSeries") is not None:
            self._TimeSeries = []
            for item in params.get("TimeSeries"):
                obj = BlobTimeSeriesItem()
                obj._deserialize(item)
                self._TimeSeries.append(obj)
        if params.get("Storage") is not None:
            self._Storage = []
            for item in params.get("Storage"):
                obj = BlobStoragePoint()
                obj._deserialize(item)
                self._Storage.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCloudFunctionMetricsRequest(AbstractModel):
    r"""DescribeCloudFunctionMetrics request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in strict ISO 8601 format with an explicit time zone (Z or ±HH:mm).</p>
        :type StartTime: str
        :param _EndTime: <p>End time in the same format as StartTime.</p>
        :type EndTime: str
        :param _Interval: <p>Aggregation granularity: 5min (span ≤ 3 days), hour (≤ 8 days), day (≤ 32 days).</p>
        :type Interval: str
        :param _Metrics: <p>Non-empty metric list: request_count, duration, mem_usage, mem_duration, status_code, path_top, error_rate.</p>
        :type Metrics: list of str
        :param _ProjectId: <p>Project ID. Filters by a single project.</p>
        :type ProjectId: str
        :param _ProjectType: <p>Project type: cloud_function, agent.</p>
        :type ProjectType: str
        :param _Env: <p>Deployment environment slug (case-sensitive): Production, Preview.</p>
        :type Env: str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Metrics = None
        self._ProjectId = None
        self._ProjectType = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in strict ISO 8601 format with an explicit time zone (Z or ±HH:mm).</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in the same format as StartTime.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>Aggregation granularity: 5min (span ≤ 3 days), hour (≤ 8 days), day (≤ 32 days).</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Metrics(self):
        r"""<p>Non-empty metric list: request_count, duration, mem_usage, mem_duration, status_code, path_top, error_rate.</p>
        :rtype: list of str
        """
        return self._Metrics

    @Metrics.setter
    def Metrics(self, Metrics):
        self._Metrics = Metrics

    @property
    def ProjectId(self):
        r"""<p>Project ID. Filters by a single project.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def ProjectType(self):
        r"""<p>Project type: cloud_function, agent.</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType

    @property
    def Env(self):
        r"""<p>Deployment environment slug (case-sensitive): Production, Preview.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._Metrics = params.get("Metrics")
        self._ProjectId = params.get("ProjectId")
        self._ProjectType = params.get("ProjectType")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCloudFunctionMetricsResponse(AbstractModel):
    r"""DescribeCloudFunctionMetrics response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>Time series metric data</p>
        :type Data: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsData`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>Time series metric data</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionMetricsData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = CloudFunctionMetricsData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeCloudFunctionProjectRequestCountRequest(AbstractModel):
    r"""DescribeCloudFunctionProjectRequestCount request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in strict ISO 8601 format with an explicit time zone. The maximum span is 32 days.</p>
        :type StartTime: str
        :param _EndTime: <p>End time in the same format as StartTime.</p>
        :type EndTime: str
        :param _ProjectType: <p>Project type: cloud_function or agent.</p>
        :type ProjectType: str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._ProjectType = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in strict ISO 8601 format with an explicit time zone. The maximum span is 32 days.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in the same format as StartTime.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ProjectType(self):
        r"""<p>Project type: cloud_function or agent.</p>
        :rtype: str
        """
        return self._ProjectType

    @ProjectType.setter
    def ProjectType(self, ProjectType):
        self._ProjectType = ProjectType


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._ProjectType = params.get("ProjectType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCloudFunctionProjectRequestCountResponse(AbstractModel):
    r"""DescribeCloudFunctionProjectRequestCount response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>Aggregated request count of the project</p>
        :type Data: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountData`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>Aggregated request count of the project</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CloudFunctionProjectRequestCountData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = CloudFunctionProjectRequestCountData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeCosTempTokenRequest(AbstractModel):
    r"""DescribeCosTempToken request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectName: <p>Project name. Temporary paths are concatenated based on it.</p>
        :type ProjectName: str
        :param _ProjectId: <p>Project ID. If ProjectName is not passed, it is used to look up the project name.</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectName = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectName(self):
        r"""<p>Project name. Temporary paths are concatenated based on it.</p>
        :rtype: str
        """
        return self._ProjectName

    @ProjectName.setter
    def ProjectName(self, ProjectName):
        self._ProjectName = ProjectName

    @property
    def ProjectId(self):
        r"""<p>Project ID. If ProjectName is not passed, it is used to look up the project name.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectName = params.get("ProjectName")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCosTempTokenResponse(AbstractModel):
    r"""DescribeCosTempToken response structure.

    """

    def __init__(self):
        r"""
        :param _Bucket: <p>COS bucket</p>
        :type Bucket: str
        :param _Region: <p>COS region</p>
        :type Region: str
        :param _TargetPath: <p>Upload path in the format of appId/projectName/timestamp</p>
        :type TargetPath: str
        :param _ExpiredTime: <p>Expiration time of the temporary key, in Unix seconds</p>
        :type ExpiredTime: int
        :param _Expiration: <p>Expiration time of the temporary key, in ISO 8601 format</p>
        :type Expiration: str
        :param _Credentials: <p>Temporary key</p>
        :type Credentials: :class:`tencentcloud.makers.v20261113.models.CosCredentials`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Bucket = None
        self._Region = None
        self._TargetPath = None
        self._ExpiredTime = None
        self._Expiration = None
        self._Credentials = None
        self._RequestId = None

    @property
    def Bucket(self):
        r"""<p>COS bucket</p>
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def Region(self):
        r"""<p>COS region</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def TargetPath(self):
        r"""<p>Upload path in the format of appId/projectName/timestamp</p>
        :rtype: str
        """
        return self._TargetPath

    @TargetPath.setter
    def TargetPath(self, TargetPath):
        self._TargetPath = TargetPath

    @property
    def ExpiredTime(self):
        r"""<p>Expiration time of the temporary key, in Unix seconds</p>
        :rtype: int
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def Expiration(self):
        r"""<p>Expiration time of the temporary key, in ISO 8601 format</p>
        :rtype: str
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Credentials(self):
        r"""<p>Temporary key</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.CosCredentials`
        """
        return self._Credentials

    @Credentials.setter
    def Credentials(self, Credentials):
        self._Credentials = Credentials

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Bucket = params.get("Bucket")
        self._Region = params.get("Region")
        self._TargetPath = params.get("TargetPath")
        self._ExpiredTime = params.get("ExpiredTime")
        self._Expiration = params.get("Expiration")
        if params.get("Credentials") is not None:
            self._Credentials = CosCredentials()
            self._Credentials._deserialize(params.get("Credentials"))
        self._RequestId = params.get("RequestId")


class DescribeDatabaseBindingsRequest(AbstractModel):
    r"""DescribeDatabaseBindings request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>Database ID</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseBindingsResponse(AbstractModel):
    r"""DescribeDatabaseBindings response structure.

    """

    def __init__(self):
        r"""
        :param _Bindings: <p>Binding list</p>
        :type Bindings: list of DatabaseBinding
        :param _TotalCount: <p>Total quantity.</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Bindings = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Bindings(self):
        r"""<p>Binding list</p>
        :rtype: list of DatabaseBinding
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
    def TotalCount(self):
        r"""<p>Total quantity.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = DatabaseBinding()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeDatabaseDetailRequest(AbstractModel):
    r"""DescribeDatabaseDetail request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID, which consists of "makers-" plus 8 lowercase letters or digits.</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID, which consists of "makers-" plus 8 lowercase letters or digits.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseDetailResponse(AbstractModel):
    r"""DescribeDatabaseDetail response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>ID of the platform-hosted PostgreSQL database, in the format of "makers-" plus 8 lowercase letters or digits</p>
        :type DatabaseId: str
        :param _Name: <p>Database name.</p><p>Database name</p>
        :type Name: str
        :param _DisplayName: <p>Display name of the database.</p><p>Display name</p>
        :type DisplayName: str
        :param _Plan: <p>Active plan. Quotas are calculated based on this plan.</p><p>Plan derived from the site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :type Plan: str
        :param _Region: <p>Region where the database resides, not the region for public request access.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the public parameter Region.</p>
        :type Region: str
        :param _ZoneId: <p>Workspace to which the database belongs.</p><p>Site to which the database belongs</p>
        :type ZoneId: str
        :param _Status: <p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p><p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED</p>
        :type Status: str
        :param _FailureCode: <p>Error code for database creation failure, for example, ProvisionFailed. It is null when the creation succeeds.</p><p>Error code. It is empty when the creation succeeds</p>
        :type FailureCode: str
        :param _StorageOverLimit: <p>Indicates whether the database is set to read-only due to storage exceeding the limit. It is false when the query fails.</p><p>It is true when the storage reaches the quota and the database has been set to read-only. It is false when the query fails.</p>
        :type StorageOverLimit: bool
        :param _DataApiHost: <p>Data API hostname. It is not returned when unavailable.</p><p>Data API hostname. It is not returned when the region is unknown.</p>
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API URL. It is not returned when unavailable.</p><p>Data API URL, in the format of https://{DataApiHost}/rest/v1. It is not returned when the region is unknown.</p>
        :type DataApiUrl: str
        :param _PublishableKey: <p>Public Data API key, starting with pk_. It is not returned when unavailable.</p><p>Public Data API key, starting with pk_. It is not returned when it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :type PublishableKey: str
        :param _CreatedOn: <p>Creation time.</p><p>Creation time, in ISO 8601 format</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Last modification time.</p><p>Last modification time, in ISO 8601 format</p>
        :type ModifiedOn: str
        :param _StorageUsedBytes: <p>Actual disk usage of the database, in bytes. It is returned only when the database is READY and the usage is read. The default value is not 0.</p>
        :type StorageUsedBytes: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Plan = None
        self._Region = None
        self._ZoneId = None
        self._Status = None
        self._FailureCode = None
        self._StorageOverLimit = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._PublishableKey = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._StorageUsedBytes = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>ID of the platform-hosted PostgreSQL database, in the format of "makers-" plus 8 lowercase letters or digits</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>Database name.</p><p>Database name</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>Display name of the database.</p><p>Display name</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Plan(self):
        r"""<p>Active plan. Quotas are calculated based on this plan.</p><p>Plan derived from the site. Valid values: plan-free, plan-makers-pro, and plan-makers-business. The maximum number of databases is calculated based on this plan.</p>
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Region(self):
        r"""<p>Region where the database resides, not the region for public request access.</p><p>Region where the database resides. Valid values: ap-guangzhou and ap-singapore. This is the database region, not the public parameter Region.</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def ZoneId(self):
        r"""<p>Workspace to which the database belongs.</p><p>Site to which the database belongs</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Status(self):
        r"""<p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED.</p><p>Database status. Valid values: CREATING, READY, MIGRATING, DELETING, DELETED, and FAILED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureCode(self):
        r"""<p>Error code for database creation failure, for example, ProvisionFailed. It is null when the creation succeeds.</p><p>Error code. It is empty when the creation succeeds</p>
        :rtype: str
        """
        return self._FailureCode

    @FailureCode.setter
    def FailureCode(self, FailureCode):
        self._FailureCode = FailureCode

    @property
    def StorageOverLimit(self):
        r"""<p>Indicates whether the database is set to read-only due to storage exceeding the limit. It is false when the query fails.</p><p>It is true when the storage reaches the quota and the database has been set to read-only. It is false when the query fails.</p>
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def DataApiHost(self):
        r"""<p>Data API hostname. It is not returned when unavailable.</p><p>Data API hostname. It is not returned when the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API URL. It is not returned when unavailable.</p><p>Data API URL, in the format of https://{DataApiHost}/rest/v1. It is not returned when the region is unknown.</p>
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def PublishableKey(self):
        r"""<p>Public Data API key, starting with pk_. It is not returned when unavailable.</p><p>Public Data API key, starting with pk_. It is not returned when it is not in the ledger. The sk_ key is only issued in RevealDatabaseCredential.</p>
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p><p>Creation time, in ISO 8601 format</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Last modification time.</p><p>Last modification time, in ISO 8601 format</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def StorageUsedBytes(self):
        r"""<p>Actual disk usage of the database, in bytes. It is returned only when the database is READY and the usage is read. The default value is not 0.</p>
        :rtype: int
        """
        return self._StorageUsedBytes

    @StorageUsedBytes.setter
    def StorageUsedBytes(self, StorageUsedBytes):
        self._StorageUsedBytes = StorageUsedBytes

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Plan = params.get("Plan")
        self._Region = params.get("Region")
        self._ZoneId = params.get("ZoneId")
        self._Status = params.get("Status")
        self._FailureCode = params.get("FailureCode")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._PublishableKey = params.get("PublishableKey")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._StorageUsedBytes = params.get("StorageUsedBytes")
        self._RequestId = params.get("RequestId")


class DescribeDatabaseObjectsRequest(AbstractModel):
    r"""DescribeDatabaseObjects request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>Database ID. The database must be in the READY state.</p>
        :type DatabaseId: str
        """
        self._ZoneId = None
        self._DatabaseId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>Database ID. The database must be in the READY state.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseObjectsResponse(AbstractModel):
    r"""DescribeDatabaseObjects response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>Database ID.</p>
        :type DatabaseId: str
        :param _Tables: <p>Tables and views in the public schema.</p>
        :type Tables: list of DatabaseTable
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Tables = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>Database ID.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Tables(self):
        r"""<p>Tables and views in the public schema.</p>
        :rtype: list of DatabaseTable
        """
        return self._Tables

    @Tables.setter
    def Tables(self, Tables):
        self._Tables = Tables

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        if params.get("Tables") is not None:
            self._Tables = []
            for item in params.get("Tables"):
                obj = DatabaseTable()
                obj._deserialize(item)
                self._Tables.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDatabaseQuotaRequest(AbstractModel):
    r"""DescribeDatabaseQuota request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabaseQuotaResponse(AbstractModel):
    r"""DescribeDatabaseQuota response structure.

    """

    def __init__(self):
        r"""
        :param _Plan: <p>Echoes the input plan. Defaults to plan-free.</p>
        :type Plan: str
        :param _Limit: <p>Maximum number of databases for this plan. For allowlisted AppIds, the value is 9007199254740991, indicating no upper limit.</p>
        :type Limit: int
        :param _Used: <p>Number of undeleted databases under this AppId</p>
        :type Used: int
        :param _StorageQuotaMb: <p>Maximum storage per database for the plan (MB)</p><p>Default value: 100</p><p>Free: 100, Pro: 8192, Business: 153600.</p>
        :type StorageQuotaMb: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Plan = None
        self._Limit = None
        self._Used = None
        self._StorageQuotaMb = None
        self._RequestId = None

    @property
    def Plan(self):
        r"""<p>Echoes the input plan. Defaults to plan-free.</p>
        :rtype: str
        """
        return self._Plan

    @Plan.setter
    def Plan(self, Plan):
        self._Plan = Plan

    @property
    def Limit(self):
        r"""<p>Maximum number of databases for this plan. For allowlisted AppIds, the value is 9007199254740991, indicating no upper limit.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Used(self):
        r"""<p>Number of undeleted databases under this AppId</p>
        :rtype: int
        """
        return self._Used

    @Used.setter
    def Used(self, Used):
        self._Used = Used

    @property
    def StorageQuotaMb(self):
        r"""<p>Maximum storage per database for the plan (MB)</p><p>Default value: 100</p><p>Free: 100, Pro: 8192, Business: 153600.</p>
        :rtype: int
        """
        return self._StorageQuotaMb

    @StorageQuotaMb.setter
    def StorageQuotaMb(self, StorageQuotaMb):
        self._StorageQuotaMb = StorageQuotaMb

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Plan = params.get("Plan")
        self._Limit = params.get("Limit")
        self._Used = params.get("Used")
        self._StorageQuotaMb = params.get("StorageQuotaMb")
        self._RequestId = params.get("RequestId")


class DescribeDatabasesRequest(AbstractModel):
    r"""DescribeDatabases request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _PageNumber: <p>Page number, starting from 1. Ignored if PageSize is not specified.</p>
        :type PageNumber: int
        :param _PageSize: <p>Number of items per page, from 1 to 100. If not specified, all items are returned.</p>
        :type PageSize: int
        :param _Filters: <p>Filter condition. An object.</p>
        :type Filters: :class:`tencentcloud.makers.v20261113.models.DatabaseFilter`
        """
        self._ZoneId = None
        self._PageNumber = None
        self._PageSize = None
        self._Filters = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def PageNumber(self):
        r"""<p>Page number, starting from 1. Ignored if PageSize is not specified.</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>Number of items per page, from 1 to 100. If not specified, all items are returned.</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Filters(self):
        r"""<p>Filter condition. An object.</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.DatabaseFilter`
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        if params.get("Filters") is not None:
            self._Filters = DatabaseFilter()
            self._Filters._deserialize(params.get("Filters"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDatabasesResponse(AbstractModel):
    r"""DescribeDatabases response structure.

    """

    def __init__(self):
        r"""
        :param _Databases: <p>Database list</p>
        :type Databases: list of Database
        :param _TotalCount: <p>Total number of filtered records, ignoring pagination</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Databases = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Databases(self):
        r"""<p>Database list</p>
        :rtype: list of Database
        """
        return self._Databases

    @Databases.setter
    def Databases(self, Databases):
        self._Databases = Databases

    @property
    def TotalCount(self):
        r"""<p>Total number of filtered records, ignoring pagination</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Databases") is not None:
            self._Databases = []
            for item in params.get("Databases"):
                obj = Database()
                obj._deserialize(item)
                self._Databases.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeDeploymentLogRequest(AbstractModel):
    r"""DescribeDeploymentLog request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _DeploymentId: <p>Deployment ID.</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>Deployment ID.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentLogResponse(AbstractModel):
    r"""DescribeDeploymentLog response structure.

    """

    def __init__(self):
        r"""
        :param _LogUrl: <p>Build log URL.</p>
        :type LogUrl: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._LogUrl = None
        self._RequestId = None

    @property
    def LogUrl(self):
        r"""<p>Build log URL.</p>
        :rtype: str
        """
        return self._LogUrl

    @LogUrl.setter
    def LogUrl(self, LogUrl):
        self._LogUrl = LogUrl

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._LogUrl = params.get("LogUrl")
        self._RequestId = params.get("RequestId")


class DescribeDeploymentsRequest(AbstractModel):
    r"""DescribeDeployments request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _DeploymentIds: <p>Query by deployment ID.</p>
        :type DeploymentIds: list of str
        :param _Filters: <p>Filter conditions.</p>
        :type Filters: list of DeploymentFilter
        :param _Offset: <p>Offset</p>
        :type Offset: int
        :param _Limit: <p>Number of items per page. Maximum value: 100.</p>
        :type Limit: int
        :param _OrderBy: <p>CreatedOn or ModifiedOn</p>
        :type OrderBy: str
        :param _OrderType: <p>Asc or Desc</p>
        :type OrderType: str
        :param _StartTime: <p>Start time.</p>
        :type StartTime: str
        :param _EndTime: <p>End time.</p>
        :type EndTime: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentIds = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._OrderBy = None
        self._OrderType = None
        self._StartTime = None
        self._EndTime = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentIds(self):
        r"""<p>Query by deployment ID.</p>
        :rtype: list of str
        """
        return self._DeploymentIds

    @DeploymentIds.setter
    def DeploymentIds(self, DeploymentIds):
        self._DeploymentIds = DeploymentIds

    @property
    def Filters(self):
        r"""<p>Filter conditions.</p>
        :rtype: list of DeploymentFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>Offset</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Number of items per page. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def OrderBy(self):
        r"""<p>CreatedOn or ModifiedOn</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderType(self):
        r"""<p>Asc or Desc</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def StartTime(self):
        r"""<p>Start time.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentIds = params.get("DeploymentIds")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = DeploymentFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._OrderBy = params.get("OrderBy")
        self._OrderType = params.get("OrderType")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeploymentsResponse(AbstractModel):
    r"""DescribeDeployments response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total.</p>
        :type TotalCount: int
        :param _Deployments: <p>Deployment list</p>
        :type Deployments: list of Deployment
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Deployments = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Deployments(self):
        r"""<p>Deployment list</p>
        :rtype: list of Deployment
        """
        return self._Deployments

    @Deployments.setter
    def Deployments(self, Deployments):
        self._Deployments = Deployments

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Deployments") is not None:
            self._Deployments = []
            for item in params.get("Deployments"):
                obj = Deployment()
                obj._deserialize(item)
                self._Deployments.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEnvironmentsRequest(AbstractModel):
    r"""DescribeEnvironments request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers zone ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Makers zone ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEnvironmentsResponse(AbstractModel):
    r"""DescribeEnvironments response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total.</p>
        :type TotalCount: int
        :param _Environments: <p>List of environments.</p>
        :type Environments: list of Environment
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Environments = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Environments(self):
        r"""<p>List of environments.</p>
        :rtype: list of Environment
        """
        return self._Environments

    @Environments.setter
    def Environments(self, Environments):
        self._Environments = Environments

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Environments") is not None:
            self._Environments = []
            for item in params.get("Environments"):
                obj = Environment()
                obj._deserialize(item)
                self._Environments.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeEventSubscriptionsRequest(AbstractModel):
    r"""DescribeEventSubscriptions request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _PageNumber: <p>Page number, starting from 1.</p>
        :type PageNumber: int
        :param _PageSize: <p>Number of entries per page. Valid range: 1–100.</p>
        :type PageSize: int
        :param _ProjectId: <p>Filters by project ID and returns records that subscribe to this project or to all projects.</p>
        :type ProjectId: str
        :param _EventType: <p>Filters by event type and returns subscriptions that include this event type. Valid values are the same as EventTypes in CreateEventSubscriptions.</p>
        :type EventType: str
        :param _NotificationType: <p>Filters by notification method. Valid values: webhook (Webhook push) and internal (in-site message).</p>
        :type NotificationType: str
        :param _IsActive: <p>Filters by enablement status.</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._PageNumber = None
        self._PageSize = None
        self._ProjectId = None
        self._EventType = None
        self._NotificationType = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def PageNumber(self):
        r"""<p>Page number, starting from 1.</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>Number of entries per page. Valid range: 1–100.</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def ProjectId(self):
        r"""<p>Filters by project ID and returns records that subscribe to this project or to all projects.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EventType(self):
        r"""<p>Filters by event type and returns subscriptions that include this event type. Valid values are the same as EventTypes in CreateEventSubscriptions.</p>
        :rtype: str
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def NotificationType(self):
        r"""<p>Filters by notification method. Valid values: webhook (Webhook push) and internal (in-site message).</p>
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def IsActive(self):
        r"""<p>Filters by enablement status.</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._ProjectId = params.get("ProjectId")
        self._EventType = params.get("EventType")
        self._NotificationType = params.get("NotificationType")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeEventSubscriptionsResponse(AbstractModel):
    r"""DescribeEventSubscriptions response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of subscriptions that meet the conditions</p>
        :type TotalCount: int
        :param _SubscriptionList: <p>Subscription list</p>
        :type SubscriptionList: list of EventSubscription
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._SubscriptionList = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of subscriptions that meet the conditions</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SubscriptionList(self):
        r"""<p>Subscription list</p>
        :rtype: list of EventSubscription
        """
        return self._SubscriptionList

    @SubscriptionList.setter
    def SubscriptionList(self, SubscriptionList):
        self._SubscriptionList = SubscriptionList

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("SubscriptionList") is not None:
            self._SubscriptionList = []
            for item in params.get("SubscriptionList"):
                obj = EventSubscription()
                obj._deserialize(item)
                self._SubscriptionList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVBindingsRequest(AbstractModel):
    r"""DescribeKVBindings request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>Filters by the exact namespace ID. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _ProjectId: <p>Filters by the exact project ID of the current site. It must contain at least one non-whitespace character.</p>
        :type ProjectId: str
        :param _Offset: <p>Offset from which to start returning rows (starting from 0, not a page number). Only non-negative safe integers are accepted. Default value: 0.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of rows to return per page. The value is an integer from 1 to 100. Default value: 20.</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>Filters by the exact namespace ID. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>Filters by the exact project ID of the current site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Offset(self):
        r"""<p>Offset from which to start returning rows (starting from 0, not a page number). Only non-negative safe integers are accepted. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of rows to return per page. The value is an integer from 1 to 100. Default value: 20.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVBindingsResponse(AbstractModel):
    r"""DescribeKVBindings response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of rows that meet all filter criteria, unaffected by Offset and Limit</p>
        :type TotalCount: int
        :param _Bindings: <p>List of bindings on this page. If there are no results on this page, it is an empty array.</p>
        :type Bindings: list of KVBindingItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Bindings = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of rows that meet all filter criteria, unaffected by Offset and Limit</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Bindings(self):
        r"""<p>List of bindings on this page. If there are no results on this page, it is an empty array.</p>
        :rtype: list of KVBindingItem
        """
        return self._Bindings

    @Bindings.setter
    def Bindings(self, Bindings):
        self._Bindings = Bindings

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Bindings") is not None:
            self._Bindings = []
            for item in params.get("Bindings"):
                obj = KVBindingItem()
                obj._deserialize(item)
                self._Bindings.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVKeysRequest(AbstractModel):
    r"""DescribeKVKeys request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _Prefix: <p>Key prefix filter. Omit this parameter if no filtering is needed. If provided, it must be 1–512 bytes of UTF-8 text, with spaces preserved. C0/C1 control characters (including DEL) and unpaired UTF-16 surrogates are not allowed.</p>
        :type Prefix: str
        :param _Cursor: <p>Opaque pagination cursor. It must be 1–4096 bytes of UTF-8 text, and unpaired UTF-16 surrogates are not allowed. Omit it on the first page. For subsequent pages, pass the non-empty NextCursor from the previous page as is. Do not pass an empty string.</p>
        :type Cursor: str
        :param _Limit: <p>Maximum number of keys to return per page. If omitted, the default value is 20. The value range is 1–1000.</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Prefix = None
        self._Cursor = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Prefix(self):
        r"""<p>Key prefix filter. Omit this parameter if no filtering is needed. If provided, it must be 1–512 bytes of UTF-8 text, with spaces preserved. C0/C1 control characters (including DEL) and unpaired UTF-16 surrogates are not allowed.</p>
        :rtype: str
        """
        return self._Prefix

    @Prefix.setter
    def Prefix(self, Prefix):
        self._Prefix = Prefix

    @property
    def Cursor(self):
        r"""<p>Opaque pagination cursor. It must be 1–4096 bytes of UTF-8 text, and unpaired UTF-16 surrogates are not allowed. Omit it on the first page. For subsequent pages, pass the non-empty NextCursor from the previous page as is. Do not pass an empty string.</p>
        :rtype: str
        """
        return self._Cursor

    @Cursor.setter
    def Cursor(self, Cursor):
        self._Cursor = Cursor

    @property
    def Limit(self):
        r"""<p>Maximum number of keys to return per page. If omitted, the default value is 20. The value range is 1–1000.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Prefix = params.get("Prefix")
        self._Cursor = params.get("Cursor")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVKeysResponse(AbstractModel):
    r"""DescribeKVKeys response structure.

    """

    def __init__(self):
        r"""
        :param _Keys: <p>List of matched key names, excluding values. An empty array is returned if no key matches.</p>
        :type Keys: list of str
        :param _NextCursor: <p>If there is a next page, pass this value as the Cursor for the next request. It is an empty string on the last page.</p>
        :type NextCursor: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Keys = None
        self._NextCursor = None
        self._RequestId = None

    @property
    def Keys(self):
        r"""<p>List of matched key names, excluding values. An empty array is returned if no key matches.</p>
        :rtype: list of str
        """
        return self._Keys

    @Keys.setter
    def Keys(self, Keys):
        self._Keys = Keys

    @property
    def NextCursor(self):
        r"""<p>If there is a next page, pass this value as the Cursor for the next request. It is an empty string on the last page.</p>
        :rtype: str
        """
        return self._NextCursor

    @NextCursor.setter
    def NextCursor(self, NextCursor):
        self._NextCursor = NextCursor

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Keys = params.get("Keys")
        self._NextCursor = params.get("NextCursor")
        self._RequestId = params.get("RequestId")


class DescribeKVNamespacesRequest(AbstractModel):
    r"""DescribeKVNamespaces request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>Exact match filter for namespace ID. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _Name: <p>Exact match filter by name. Fuzzy match with LIKE is not supported. The value must be 1–63 ASCII letters, digits, underscores, or hyphens.</p>
        :type Name: str
        :param _Offset: <p>Offset from which to start returning rows (starting from 0, not a page number). Only non-negative safe integers are accepted. Default value: 0.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of rows to return per page. The value must be an integer from 1 to 100. Default value: 20.</p>
        :type Limit: int
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Name = None
        self._Offset = None
        self._Limit = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>Exact match filter for namespace ID. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Name(self):
        r"""<p>Exact match filter by name. Fuzzy match with LIKE is not supported. The value must be 1–63 ASCII letters, digits, underscores, or hyphens.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Offset(self):
        r"""<p>Offset from which to start returning rows (starting from 0, not a page number). Only non-negative safe integers are accepted. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of rows to return per page. The value must be an integer from 1 to 100. Default value: 20.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Name = params.get("Name")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVNamespacesResponse(AbstractModel):
    r"""DescribeKVNamespaces response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of rows that meet all filter conditions, unaffected by Offset and Limit.</p>
        :type TotalCount: int
        :param _Namespaces: <p>List of namespaces on this page. If there are no results on this page, an empty array is returned.</p>
        :type Namespaces: list of KVNamespaceItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Namespaces = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of rows that meet all filter conditions, unaffected by Offset and Limit.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Namespaces(self):
        r"""<p>List of namespaces on this page. If there are no results on this page, an empty array is returned.</p>
        :rtype: list of KVNamespaceItem
        """
        return self._Namespaces

    @Namespaces.setter
    def Namespaces(self, Namespaces):
        self._Namespaces = Namespaces

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Namespaces") is not None:
            self._Namespaces = []
            for item in params.get("Namespaces"):
                obj = KVNamespaceItem()
                obj._deserialize(item)
                self._Namespaces.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeKVRecordRequest(AbstractModel):
    r"""DescribeKVRecord request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 text, 1–512 bytes. Spaces are preserved. C0/C1 control characters (including DEL) or unpaired UTF-16 surrogates are not allowed.</p>
        :type Key: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>KV namespace ID under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 text, 1–512 bytes. Spaces are preserved. C0/C1 control characters (including DEL) or unpaired UTF-16 surrogates are not allowed.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeKVRecordResponse(AbstractModel):
    r"""DescribeKVRecord response structure.

    """

    def __init__(self):
        r"""
        :param _Found: <p>true if the key exists; false only if the key is confirmed not to exist</p>
        :type Found: bool
        :param _Value: <p>Text if the key exists, and empty text is also considered a hit; null only if the key is confirmed missing</p>
        :type Value: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Found = None
        self._Value = None
        self._RequestId = None

    @property
    def Found(self):
        r"""<p>true if the key exists; false only if the key is confirmed not to exist</p>
        :rtype: bool
        """
        return self._Found

    @Found.setter
    def Found(self, Found):
        self._Found = Found

    @property
    def Value(self):
        r"""<p>Text if the key exists, and empty text is also considered a hit; null only if the key is confirmed missing</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Found = params.get("Found")
        self._Value = params.get("Value")
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareEnvsRequest(AbstractModel):
    r"""DescribePlatformMiddlewareEnvs request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareEnvsResponse(AbstractModel):
    r"""DescribePlatformMiddlewareEnvs response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareKvBindsRequest(AbstractModel):
    r"""DescribePlatformMiddlewareKvBinds request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareKvBindsResponse(AbstractModel):
    r"""DescribePlatformMiddlewareKvBinds response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareRequest(AbstractModel):
    r"""DescribePlatformMiddleware request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        """
        self._ZoneId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareResponse(AbstractModel):
    r"""DescribePlatformMiddleware response structure.

    """

    def __init__(self):
        r"""
        :param _Scripts: <p>Middleware list.</p>
        :type Scripts: list of MiddlewareScript
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Scripts = None
        self._RequestId = None

    @property
    def Scripts(self):
        r"""<p>Middleware list.</p>
        :rtype: list of MiddlewareScript
        """
        return self._Scripts

    @Scripts.setter
    def Scripts(self, Scripts):
        self._Scripts = Scripts

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Scripts") is not None:
            self._Scripts = []
            for item in params.get("Scripts"):
                obj = MiddlewareScript()
                obj._deserialize(item)
                self._Scripts.append(obj)
        self._RequestId = params.get("RequestId")


class DescribePlatformMiddlewareTokenRequest(AbstractModel):
    r"""DescribePlatformMiddlewareToken request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        :param _FileName: <p>Middleware file name.</p>
        :type FileName: str
        """
        self._ZoneId = None
        self._FileName = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>Middleware file name.</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribePlatformMiddlewareTokenResponse(AbstractModel):
    r"""DescribePlatformMiddlewareToken response structure.

    """

    def __init__(self):
        r"""
        :param _Bucket: <p>Tencent Cloud COS bucket.</p>
        :type Bucket: str
        :param _Region: <p>Tencent Cloud COS region.</p>
        :type Region: str
        :param _SourceKey: <p>Actual upload path, which is passed in when calling ModifyPlatformMiddleware.</p>
        :type SourceKey: str
        :param _TmpSecretId: <p>Temporary secret ID of the Tencent Cloud COS bucket.</p>
        :type TmpSecretId: str
        :param _TmpSecretKey: <p>Temporary secret Key of the Tencent Cloud COS bucket.</p>
        :type TmpSecretKey: str
        :param _SessionToken: <p>Tencent Cloud COS Token.</p>
        :type SessionToken: str
        :param _ExpiredTime: <p>Expiration timestamp of the temporary secret key.</p><p>Unit: second</p>
        :type ExpiredTime: int
        :param _MaxFileSizeBytes: <p>Maximum upload file size.</p><p>Unit: byte</p>
        :type MaxFileSizeBytes: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Bucket = None
        self._Region = None
        self._SourceKey = None
        self._TmpSecretId = None
        self._TmpSecretKey = None
        self._SessionToken = None
        self._ExpiredTime = None
        self._MaxFileSizeBytes = None
        self._RequestId = None

    @property
    def Bucket(self):
        r"""<p>Tencent Cloud COS bucket.</p>
        :rtype: str
        """
        return self._Bucket

    @Bucket.setter
    def Bucket(self, Bucket):
        self._Bucket = Bucket

    @property
    def Region(self):
        r"""<p>Tencent Cloud COS region.</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def SourceKey(self):
        r"""<p>Actual upload path, which is passed in when calling ModifyPlatformMiddleware.</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey

    @property
    def TmpSecretId(self):
        r"""<p>Temporary secret ID of the Tencent Cloud COS bucket.</p>
        :rtype: str
        """
        return self._TmpSecretId

    @TmpSecretId.setter
    def TmpSecretId(self, TmpSecretId):
        self._TmpSecretId = TmpSecretId

    @property
    def TmpSecretKey(self):
        r"""<p>Temporary secret Key of the Tencent Cloud COS bucket.</p>
        :rtype: str
        """
        return self._TmpSecretKey

    @TmpSecretKey.setter
    def TmpSecretKey(self, TmpSecretKey):
        self._TmpSecretKey = TmpSecretKey

    @property
    def SessionToken(self):
        r"""<p>Tencent Cloud COS Token.</p>
        :rtype: str
        """
        return self._SessionToken

    @SessionToken.setter
    def SessionToken(self, SessionToken):
        self._SessionToken = SessionToken

    @property
    def ExpiredTime(self):
        r"""<p>Expiration timestamp of the temporary secret key.</p><p>Unit: second</p>
        :rtype: int
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def MaxFileSizeBytes(self):
        r"""<p>Maximum upload file size.</p><p>Unit: byte</p>
        :rtype: int
        """
        return self._MaxFileSizeBytes

    @MaxFileSizeBytes.setter
    def MaxFileSizeBytes(self, MaxFileSizeBytes):
        self._MaxFileSizeBytes = MaxFileSizeBytes

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Bucket = params.get("Bucket")
        self._Region = params.get("Region")
        self._SourceKey = params.get("SourceKey")
        self._TmpSecretId = params.get("TmpSecretId")
        self._TmpSecretKey = params.get("TmpSecretKey")
        self._SessionToken = params.get("SessionToken")
        self._ExpiredTime = params.get("ExpiredTime")
        self._MaxFileSizeBytes = params.get("MaxFileSizeBytes")
        self._RequestId = params.get("RequestId")


class DescribeProjectDatabasesRequest(AbstractModel):
    r"""DescribeProjectDatabases request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard uses it to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectDatabasesResponse(AbstractModel):
    r"""DescribeProjectDatabases response structure.

    """

    def __init__(self):
        r"""
        :param _Databases: <p>Undeleted databases bound to the project.</p><p>Bound databases</p>
        :type Databases: list of ProjectDatabase
        :param _TotalCount: <p>Total number of matched entries.</p><p>Total count</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Databases = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Databases(self):
        r"""<p>Undeleted databases bound to the project.</p><p>Bound databases</p>
        :rtype: list of ProjectDatabase
        """
        return self._Databases

    @Databases.setter
    def Databases(self, Databases):
        self._Databases = Databases

    @property
    def TotalCount(self):
        r"""<p>Total number of matched entries.</p><p>Total count</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Databases") is not None:
            self._Databases = []
            for item in params.get("Databases"):
                obj = ProjectDatabase()
                obj._deserialize(item)
                self._Databases.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeProjectEnvsRequest(AbstractModel):
    r"""DescribeProjectEnvs request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Env: <p>Only return variables for this environment slug.</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>Only return variables for this environment slug.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectEnvsResponse(AbstractModel):
    r"""DescribeProjectEnvs response structure.

    """

    def __init__(self):
        r"""
        :param _EnvVars: <p>Environment variable.</p>
        :type EnvVars: list of EnvVar
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._EnvVars = None
        self._RequestId = None

    @property
    def EnvVars(self):
        r"""<p>Environment variable.</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeProjectsRequest(AbstractModel):
    r"""DescribeProjects request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _Offset: <p>Page offset, starting from 0. The backend skips Offset * Limit records.</p>
        :type Offset: int
        :param _Limit: <p>Number of entries per page. Maximum value: 100.</p>
        :type Limit: int
        :param _Filters: <p>Filter conditions. Valid values of Name: ProjectId, Name, Status, and Provider.</p>
        :type Filters: list of ProjectFilter
        :param _ProjectIds: <p>Query by project ID</p>
        :type ProjectIds: list of str
        :param _OrderBy: <p>Sorting field. Valid values: CreatedOn and ModifiedOn. Default value: CreatedOn.</p>
        :type OrderBy: str
        :param _OrderType: <p>Sorting order. Valid values: Asc, Desc, ASC, and DESC. Default value: DESC.</p>
        :type OrderType: str
        :param _Source: <p>Source. Only Upload projects are returned when the value is drop.</p>
        :type Source: str
        :param _Query: <p>Fuzzy search by project name</p>
        :type Query: str
        """
        self._ZoneId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._ProjectIds = None
        self._OrderBy = None
        self._OrderType = None
        self._Source = None
        self._Query = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Offset(self):
        r"""<p>Page offset, starting from 0. The backend skips Offset * Limit records.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Number of entries per page. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>Filter conditions. Valid values of Name: ProjectId, Name, Status, and Provider.</p>
        :rtype: list of ProjectFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def ProjectIds(self):
        r"""<p>Query by project ID</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def OrderBy(self):
        r"""<p>Sorting field. Valid values: CreatedOn and ModifiedOn. Default value: CreatedOn.</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderType(self):
        r"""<p>Sorting order. Valid values: Asc, Desc, ASC, and DESC. Default value: DESC.</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Source(self):
        r"""<p>Source. Only Upload projects are returned when the value is drop.</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Query(self):
        r"""<p>Fuzzy search by project name</p>
        :rtype: str
        """
        return self._Query

    @Query.setter
    def Query(self, Query):
        self._Query = Query


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = ProjectFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._ProjectIds = params.get("ProjectIds")
        self._OrderBy = params.get("OrderBy")
        self._OrderType = params.get("OrderType")
        self._Source = params.get("Source")
        self._Query = params.get("Query")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProjectsResponse(AbstractModel):
    r"""DescribeProjects response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total.</p>
        :type TotalCount: int
        :param _Projects: <p>List of projects.</p>
        :type Projects: list of Project
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Projects = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Projects(self):
        r"""<p>List of projects.</p>
        :rtype: list of Project
        """
        return self._Projects

    @Projects.setter
    def Projects(self, Projects):
        self._Projects = Projects

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("Projects") is not None:
            self._Projects = []
            for item in params.get("Projects"):
                obj = Project()
                obj._deserialize(item)
                self._Projects.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingFunctionAnalysisDataRequest(AbstractModel):
    r"""DescribeTimingFunctionAnalysisData request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in ISO 8601 format with a time zone.</p>
        :type StartTime: str
        :param _EndTime: <p>End time in ISO 8601 format with a time zone.</p>
        :type EndTime: str
        :param _Interval: <p>Time granularity: min, 5min, hour, and day.</p>
        :type Interval: str
        :param _MetricNames: <p>List of metric names: function_requestCount, function_cpuCostTime, function_wallClockTime, and p50/p90/p99 percentile metrics.</p>
        :type MetricNames: list of str
        :param _Filters: <p>List of filter conditions</p>
        :type Filters: list of AnalysisFilter
        :param _Area: <p>Statistical region: global, mainland, and overseas.</p>
        :type Area: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Env: <p>Deployment environment slug</p>
        :type Env: str
        :param _Hosts: <p>List of specified domain names</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._MetricNames = None
        self._Filters = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in ISO 8601 format with a time zone.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in ISO 8601 format with a time zone.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>Time granularity: min, 5min, hour, and day.</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MetricNames(self):
        r"""<p>List of metric names: function_requestCount, function_cpuCostTime, function_wallClockTime, and p50/p90/p99 percentile metrics.</p>
        :rtype: list of str
        """
        return self._MetricNames

    @MetricNames.setter
    def MetricNames(self, MetricNames):
        self._MetricNames = MetricNames

    @property
    def Filters(self):
        r"""<p>List of filter conditions</p>
        :rtype: list of AnalysisFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Area(self):
        r"""<p>Statistical region: global, mainland, and overseas.</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>Deployment environment slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>List of specified domain names</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._MetricNames = params.get("MetricNames")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = AnalysisFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingFunctionAnalysisDataResponse(AbstractModel):
    r"""DescribeTimingFunctionAnalysisData response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>List of edge function time series data</p>
        :type Data: list of L7AnalysisDataItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>List of edge function time series data</p>
        :rtype: list of L7AnalysisDataItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = L7AnalysisDataItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingFunctionRequestCountDataRequest(AbstractModel):
    r"""DescribeTimingFunctionRequestCountData request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in ISO 8601 format with time zone.</p>
        :type StartTime: str
        :param _EndTime: <p>End time in ISO 8601 format with time zone.</p>
        :type EndTime: str
        :param _Interval: <p>Time granularity: min, 5min, hour, and day.</p>
        :type Interval: str
        :param _Area: <p>Statistical region: global, mainland, and overseas.</p>
        :type Area: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Env: <p>Deployment environment slug</p>
        :type Env: str
        :param _Hosts: <p>Specified domain list</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in ISO 8601 format with time zone.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in ISO 8601 format with time zone.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>Time granularity: min, 5min, hour, and day.</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Area(self):
        r"""<p>Statistical region: global, mainland, and overseas.</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>Deployment environment slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>Specified domain list</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingFunctionRequestCountDataResponse(AbstractModel):
    r"""DescribeTimingFunctionRequestCountData response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>Three curves: total requests, successful executions, and abnormal executions.</p>
        :type Data: list of GroupedTypeValueItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>Three curves: total requests, successful executions, and abnormal executions.</p>
        :rtype: list of GroupedTypeValueItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = GroupedTypeValueItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeTimingL7StatusCategoryDataRequest(AbstractModel):
    r"""DescribeTimingL7StatusCategoryData request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time, in ISO 8601 format with time zone</p>
        :type StartTime: str
        :param _EndTime: <p>End time, in ISO 8601 format with time zone</p>
        :type EndTime: str
        :param _Interval: <p>Time granularity: min, 5min, hour, day</p>
        :type Interval: str
        :param _Filters: <p>List of filter conditions</p>
        :type Filters: list of AnalysisFilter
        :param _Area: <p>Statistical region: global, mainland, overseas</p>
        :type Area: str
        :param _ProjectId: <p>Project ID, filter by a single project</p>
        :type ProjectId: str
        :param _Env: <p>Deployment environment slug</p>
        :type Env: str
        :param _Hosts: <p>Specified list of domain names (takes precedence over automatic domain lookup by ProjectId)</p>
        :type Hosts: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._Filters = None
        self._Area = None
        self._ProjectId = None
        self._Env = None
        self._Hosts = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time, in ISO 8601 format with time zone</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time, in ISO 8601 format with time zone</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>Time granularity: min, 5min, hour, day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Filters(self):
        r"""<p>List of filter conditions</p>
        :rtype: list of AnalysisFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Area(self):
        r"""<p>Statistical region: global, mainland, overseas</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def ProjectId(self):
        r"""<p>Project ID, filter by a single project</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Env(self):
        r"""<p>Deployment environment slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def Hosts(self):
        r"""<p>Specified list of domain names (takes precedence over automatic domain lookup by ProjectId)</p>
        :rtype: list of str
        """
        return self._Hosts

    @Hosts.setter
    def Hosts(self, Hosts):
        self._Hosts = Hosts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = AnalysisFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Area = params.get("Area")
        self._ProjectId = params.get("ProjectId")
        self._Env = params.get("Env")
        self._Hosts = params.get("Hosts")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeTimingL7StatusCategoryDataResponse(AbstractModel):
    r"""DescribeTimingL7StatusCategoryData response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>Five time series curves categorized by status code</p>
        :type Data: list of GroupedTypeValueItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>Five time series curves categorized by status code</p>
        :rtype: list of GroupedTypeValueItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = GroupedTypeValueItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeZoneCustomDomainsRequest(AbstractModel):
    r"""DescribeZoneCustomDomains request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _CustomDomains: <p>Only query these domains. If not specified, all domains under the project are returned.</p>
        :type CustomDomains: list of CustomDomainInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._CustomDomains = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def CustomDomains(self):
        r"""<p>Only query these domains. If not specified, all domains under the project are returned.</p>
        :rtype: list of CustomDomainInput
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("CustomDomains") is not None:
            self._CustomDomains = []
            for item in params.get("CustomDomains"):
                obj = CustomDomainInput()
                obj._deserialize(item)
                self._CustomDomains.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeZoneCustomDomainsResponse(AbstractModel):
    r"""DescribeZoneCustomDomains response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total.</p>
        :type TotalCount: int
        :param _PagesDomains: <p>Domain list.</p>
        :type PagesDomains: list of ZoneDomain
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._PagesDomains = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def PagesDomains(self):
        r"""<p>Domain list.</p>
        :rtype: list of ZoneDomain
        """
        return self._PagesDomains

    @PagesDomains.setter
    def PagesDomains(self, PagesDomains):
        self._PagesDomains = PagesDomains

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("PagesDomains") is not None:
            self._PagesDomains = []
            for item in params.get("PagesDomains"):
                obj = ZoneDomain()
                obj._deserialize(item)
                self._PagesDomains.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeZoneL7AnalysisDataRequest(AbstractModel):
    r"""DescribeZoneL7AnalysisData request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _StartTime: <p>Start time in ISO 8601 format with time zone, for example, 2026-12-08T15:00:00+08:00. The maximum span is 32 days.</p>
        :type StartTime: str
        :param _EndTime: <p>End time in ISO 8601 format with time zone</p>
        :type EndTime: str
        :param _Interval: <p>Time granularity: min, 5min, hour, day</p>
        :type Interval: str
        :param _MetricNames: <p>List of metric names, such as l7Flow_flux, l7Flow_request, and l7Flow_bandwidth</p>
        :type MetricNames: list of str
        """
        self._ZoneId = None
        self._StartTime = None
        self._EndTime = None
        self._Interval = None
        self._MetricNames = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def StartTime(self):
        r"""<p>Start time in ISO 8601 format with time zone, for example, 2026-12-08T15:00:00+08:00. The maximum span is 32 days.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time in ISO 8601 format with time zone</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Interval(self):
        r"""<p>Time granularity: min, 5min, hour, day</p>
        :rtype: str
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MetricNames(self):
        r"""<p>List of metric names, such as l7Flow_flux, l7Flow_request, and l7Flow_bandwidth</p>
        :rtype: list of str
        """
        return self._MetricNames

    @MetricNames.setter
    def MetricNames(self, MetricNames):
        self._MetricNames = MetricNames


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Interval = params.get("Interval")
        self._MetricNames = params.get("MetricNames")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeZoneL7AnalysisDataResponse(AbstractModel):
    r"""DescribeZoneL7AnalysisData response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>List of L7 access time series data</p>
        :type Data: list of L7AnalysisDataItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>List of L7 access time series data</p>
        :rtype: list of L7AnalysisDataItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = L7AnalysisDataItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DnsVerification(AbstractModel):
    r"""DNS ownership verification record.

    """

    def __init__(self):
        r"""
        :param _RecordType: <p>Record type. Valid value: TXT.</p>
        :type RecordType: str
        :param _Subdomain: <p>Host record.</p>
        :type Subdomain: str
        :param _RecordValue: <p>Record value.</p>
        :type RecordValue: str
        """
        self._RecordType = None
        self._Subdomain = None
        self._RecordValue = None

    @property
    def RecordType(self):
        r"""<p>Record type. Valid value: TXT.</p>
        :rtype: str
        """
        return self._RecordType

    @RecordType.setter
    def RecordType(self, RecordType):
        self._RecordType = RecordType

    @property
    def Subdomain(self):
        r"""<p>Host record.</p>
        :rtype: str
        """
        return self._Subdomain

    @Subdomain.setter
    def Subdomain(self, Subdomain):
        self._Subdomain = Subdomain

    @property
    def RecordValue(self):
        r"""<p>Record value.</p>
        :rtype: str
        """
        return self._RecordValue

    @RecordValue.setter
    def RecordValue(self, RecordValue):
        self._RecordValue = RecordValue


    def _deserialize(self, params):
        self._RecordType = params.get("RecordType")
        self._Subdomain = params.get("Subdomain")
        self._RecordValue = params.get("RecordValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvVar(AbstractModel):
    r"""Environment variable. If Env is omitted or an empty array, it indicates global, and when written, it expands to all current environments of the project.

    """

    def __init__(self):
        r"""
        :param _Key: <p>Variable name, up to 255 characters</p>
        :type Key: str
        :param _Value: <p>Variable value, up to 1000 characters</p>
        :type Value: str
        :param _Id: <p>Variable ID. Do not pass this parameter when creating.</p>
        :type Id: int
        :param _Comment: <p>Remarks, up to 255 characters</p>
        :type Comment: str
        :param _Env: <p>slug of the environment where the variable takes effect, such as Production and Preview. Environments of multiple lines with the same Key cannot overlap.</p>
        :type Env: list of str
        """
        self._Key = None
        self._Value = None
        self._Id = None
        self._Comment = None
        self._Env = None

    @property
    def Key(self):
        r"""<p>Variable name, up to 255 characters</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Variable value, up to 1000 characters</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Id(self):
        r"""<p>Variable ID. Do not pass this parameter when creating.</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Comment(self):
        r"""<p>Remarks, up to 255 characters</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def Env(self):
        r"""<p>slug of the environment where the variable takes effect, such as Production and Preview. Environments of multiple lines with the same Key cannot overlap.</p>
        :rtype: list of str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Id = params.get("Id")
        self._Comment = params.get("Comment")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Environment(AbstractModel):
    r"""Environment.

    """

    def __init__(self):
        r"""
        :param _Slug: <p>Environment identifier. It cannot be changed after creation.</p>
        :type Slug: str
        :param _Name: <p>Environment name.</p>
        :type Name: str
        :param _Type: <p>Production,Preview,Custom</p>
        :type Type: str
        :param _Branches: <p>Associated branch. Wildcards are supported.</p>
        :type Branches: list of str
        :param _AutoDeploy: <p>Indicates whether to deploy automatically. The value is always true for Production.</p>
        :type AutoDeploy: bool
        :param _CustomDomains: <p>Bound custom domain name.</p>
        :type CustomDomains: list of str
        :param _EnvVars: <p>Environment variable.</p>
        :type EnvVars: list of EnvironmentEnvVar
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Update time.</p>
        :type ModifiedOn: str
        """
        self._Slug = None
        self._Name = None
        self._Type = None
        self._Branches = None
        self._AutoDeploy = None
        self._CustomDomains = None
        self._EnvVars = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def Slug(self):
        r"""<p>Environment identifier. It cannot be changed after creation.</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Name(self):
        r"""<p>Environment name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>Production,Preview,Custom</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Branches(self):
        r"""<p>Associated branch. Wildcards are supported.</p>
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>Indicates whether to deploy automatically. The value is always true for Production.</p>
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def CustomDomains(self):
        r"""<p>Bound custom domain name.</p>
        :rtype: list of str
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains

    @property
    def EnvVars(self):
        r"""<p>Environment variable.</p>
        :rtype: list of EnvironmentEnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Update time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._Slug = params.get("Slug")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        self._CustomDomains = params.get("CustomDomains")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentEnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvironmentEnvVar(AbstractModel):
    r"""Variables on the environment.

    """

    def __init__(self):
        r"""
        :param _Id: <p>Variable ID.</p>
        :type Id: int
        :param _Key: <p>Variable name.</p>
        :type Key: str
        :param _Value: <p>Variable value.</p>
        :type Value: str
        :param _Comment: <p>Remarks.</p>
        :type Comment: str
        :param _Env: <p>slug of the environment where the variable takes effect.</p>
        :type Env: list of str
        """
        self._Id = None
        self._Key = None
        self._Value = None
        self._Comment = None
        self._Env = None

    @property
    def Id(self):
        r"""<p>Variable ID.</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Key(self):
        r"""<p>Variable name.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Variable value.</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Comment(self):
        r"""<p>Remarks.</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment

    @property
    def Env(self):
        r"""<p>slug of the environment where the variable takes effect.</p>
        :rtype: list of str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Comment = params.get("Comment")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EnvironmentVariableInput(AbstractModel):
    r"""Environment-specific environment variables

    """

    def __init__(self):
        r"""
        :param _Id: <p>Environment variable ID. Only used by ModifyEnvironment: Pass in the ID of an existing variable to modify it by ID (Key can be changed); CreateEnvironment ignores this field.</p>
        :type Id: int
        :param _Key: <p>Variable name, up to 255 characters, must be unique within the same request.</p>
        :type Key: str
        :param _Value: <p>Variable value, up to 1000 characters.</p>
        :type Value: str
        :param _Comment: <p>Remarks, up to 255 characters.</p>
        :type Comment: str
        """
        self._Id = None
        self._Key = None
        self._Value = None
        self._Comment = None

    @property
    def Id(self):
        r"""<p>Environment variable ID. Only used by ModifyEnvironment: Pass in the ID of an existing variable to modify it by ID (Key can be changed); CreateEnvironment ignores this field.</p>
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Key(self):
        r"""<p>Variable name, up to 255 characters, must be unique within the same request.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Variable value, up to 1000 characters.</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Comment(self):
        r"""<p>Remarks, up to 255 characters.</p>
        :rtype: str
        """
        return self._Comment

    @Comment.setter
    def Comment(self, Comment):
        self._Comment = Comment


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._Comment = params.get("Comment")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EventSubscription(AbstractModel):
    r"""Event subscription details.

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>Subscription ID.</p>
        :type SubscriptionId: str
        :param _ZoneId: <p>Site ID.</p>
        :type ZoneId: str
        :param _ProjectIds: <p>List of project IDs subscribed. A null value indicates all projects under the site are subscribed.</p>
        :type ProjectIds: list of str
        :param _EventTypes: <p>List of subscribed event types.</p>
        :type EventTypes: list of str
        :param _NotificationType: <p>Notification method: webhook (Webhook push) or internal (in-site message).</p>
        :type NotificationType: str
        :param _TargetUrl: <p>Webhook push URL. It is null for non-webhook methods.</p>
        :type TargetUrl: str
        :param _IsActive: <p>Whether to enable.</p>
        :type IsActive: bool
        :param _CreatedAt: <p>Creation time in ISO 8601 format (UTC).</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>Update time in ISO 8601 format (UTC).</p>
        :type UpdatedAt: str
        """
        self._SubscriptionId = None
        self._ZoneId = None
        self._ProjectIds = None
        self._EventTypes = None
        self._NotificationType = None
        self._TargetUrl = None
        self._IsActive = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def SubscriptionId(self):
        r"""<p>Subscription ID.</p>
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def ZoneId(self):
        r"""<p>Site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectIds(self):
        r"""<p>List of project IDs subscribed. A null value indicates all projects under the site are subscribed.</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def EventTypes(self):
        r"""<p>List of subscribed event types.</p>
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def NotificationType(self):
        r"""<p>Notification method: webhook (Webhook push) or internal (in-site message).</p>
        :rtype: str
        """
        return self._NotificationType

    @NotificationType.setter
    def NotificationType(self, NotificationType):
        self._NotificationType = NotificationType

    @property
    def TargetUrl(self):
        r"""<p>Webhook push URL. It is null for non-webhook methods.</p>
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def IsActive(self):
        r"""<p>Whether to enable.</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive

    @property
    def CreatedAt(self):
        r"""<p>Creation time in ISO 8601 format (UTC).</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>Update time in ISO 8601 format (UTC).</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._ZoneId = params.get("ZoneId")
        self._ProjectIds = params.get("ProjectIds")
        self._EventTypes = params.get("EventTypes")
        self._NotificationType = params.get("NotificationType")
        self._TargetUrl = params.get("TargetUrl")
        self._IsActive = params.get("IsActive")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExecuteDatabaseStatementRequest(AbstractModel):
    r"""ExecuteDatabaseStatement request structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p>
        :type DatabaseId: str
        :param _Scope: <p>Only ADMIN is supported. The historical lowercase admin is also compatible.</p>
        :type Scope: str
        :param _SQL: <p>SQL statement to execute, up to 10,000 characters. When executed through the console, each statement has a timeout of 15 seconds and returns up to 200 rows.</p>
        :type SQL: str
        :param _Parameters: <p>Binding parameters, as a JSON array string. Only one SQL statement is allowed when this parameter is used.</p>
        :type Parameters: str
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p>
        :type ZoneId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._SQL = None
        self._Parameters = None
        self._ZoneId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>Only ADMIN is supported. The historical lowercase admin is also compatible.</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def SQL(self):
        r"""<p>SQL statement to execute, up to 10,000 characters. When executed through the console, each statement has a timeout of 15 seconds and returns up to 200 rows.</p>
        :rtype: str
        """
        return self._SQL

    @SQL.setter
    def SQL(self, SQL):
        self._SQL = SQL

    @property
    def Parameters(self):
        r"""<p>Binding parameters, as a JSON array string. Only one SQL statement is allowed when this parameter is used.</p>
        :rtype: str
        """
        return self._Parameters

    @Parameters.setter
    def Parameters(self, Parameters):
        self._Parameters = Parameters

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        self._SQL = params.get("SQL")
        self._Parameters = params.get("Parameters")
        self._ZoneId = params.get("ZoneId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExecuteDatabaseStatementResponse(AbstractModel):
    r"""ExecuteDatabaseStatement response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p>
        :type DatabaseId: str
        :param _Scope: <p>Actual execution scope. The value ADMIN is returned.</p>
        :type Scope: str
        :param _Command: <p>PostgreSQL command tag of the last statement.</p>
        :type Command: str
        :param _RowCount: <p>Number of rows affected or returned by the last statement.</p>
        :type RowCount: int
        :param _Rows: <p>Row results of the last statement, as a JSON array string.</p>
        :type Rows: str
        :param _Truncated: <p>Whether the result of the last statement is truncated.</p>
        :type Truncated: bool
        :param _Results: <p>JSON array string of row-by-row results. The decoded Rows is an array.</p>
        :type Results: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._Command = None
        self._RowCount = None
        self._Rows = None
        self._Truncated = None
        self._Results = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>Actual execution scope. The value ADMIN is returned.</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Command(self):
        r"""<p>PostgreSQL command tag of the last statement.</p>
        :rtype: str
        """
        return self._Command

    @Command.setter
    def Command(self, Command):
        self._Command = Command

    @property
    def RowCount(self):
        r"""<p>Number of rows affected or returned by the last statement.</p>
        :rtype: int
        """
        return self._RowCount

    @RowCount.setter
    def RowCount(self, RowCount):
        self._RowCount = RowCount

    @property
    def Rows(self):
        r"""<p>Row results of the last statement, as a JSON array string.</p>
        :rtype: str
        """
        return self._Rows

    @Rows.setter
    def Rows(self, Rows):
        self._Rows = Rows

    @property
    def Truncated(self):
        r"""<p>Whether the result of the last statement is truncated.</p>
        :rtype: bool
        """
        return self._Truncated

    @Truncated.setter
    def Truncated(self, Truncated):
        self._Truncated = Truncated

    @property
    def Results(self):
        r"""<p>JSON array string of row-by-row results. The decoded Rows is an array.</p>
        :rtype: str
        """
        return self._Results

    @Results.setter
    def Results(self, Results):
        self._Results = Results

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        self._Command = params.get("Command")
        self._RowCount = params.get("RowCount")
        self._Rows = params.get("Rows")
        self._Truncated = params.get("Truncated")
        self._Results = params.get("Results")
        self._RequestId = params.get("RequestId")


class FileVerification(AbstractModel):
    r"""File ownership verification information.

    """

    def __init__(self):
        r"""
        :param _Path: <p>Verification file path.</p>
        :type Path: str
        :param _Content: <p>Verification file content.</p>
        :type Content: str
        """
        self._Path = None
        self._Content = None

    @property
    def Path(self):
        r"""<p>Verification file path.</p>
        :rtype: str
        """
        return self._Path

    @Path.setter
    def Path(self, Path):
        self._Path = Path

    @property
    def Content(self):
        r"""<p>Verification file content.</p>
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content


    def _deserialize(self, params):
        self._Path = params.get("Path")
        self._Content = params.get("Content")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForceRedirectConfig(AbstractModel):
    r"""Forced HTTPS redirect

    """

    def __init__(self):
        r"""
        :param _Switch: on or off
        :type Switch: str
        :param _RedirectStatusCode: 301,302,307,308
        :type RedirectStatusCode: int
        """
        self._Switch = None
        self._RedirectStatusCode = None

    @property
    def Switch(self):
        r"""on or off
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch

    @property
    def RedirectStatusCode(self):
        r"""301,302,307,308
        :rtype: int
        """
        return self._RedirectStatusCode

    @RedirectStatusCode.setter
    def RedirectStatusCode(self, RedirectStatusCode):
        self._RedirectStatusCode = RedirectStatusCode


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        self._RedirectStatusCode = params.get("RedirectStatusCode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GroupedTypeValueItem(AbstractModel):
    r"""Grouped time series curves (such as status code categories or execution statuses)

    """

    def __init__(self):
        r"""
        :param _Type: <p>Group identifier, such as 1XX–5XX or total/ok/exception.</p>
        :type Type: str
        :param _Legend: <p>Legend name of the curve.</p>
        :type Legend: str
        :param _TypeValue: <p>List of metric time series in this group.</p>
        :type TypeValue: list of MetricTypeValue
        """
        self._Type = None
        self._Legend = None
        self._TypeValue = None

    @property
    def Type(self):
        r"""<p>Group identifier, such as 1XX–5XX or total/ok/exception.</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Legend(self):
        r"""<p>Legend name of the curve.</p>
        :rtype: str
        """
        return self._Legend

    @Legend.setter
    def Legend(self, Legend):
        self._Legend = Legend

    @property
    def TypeValue(self):
        r"""<p>List of metric time series in this group.</p>
        :rtype: list of MetricTypeValue
        """
        return self._TypeValue

    @TypeValue.setter
    def TypeValue(self, TypeValue):
        self._TypeValue = TypeValue


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Legend = params.get("Legend")
        if params.get("TypeValue") is not None:
            self._TypeValue = []
            for item in params.get("TypeValue"):
                obj = MetricTypeValue()
                obj._deserialize(item)
                self._TypeValue.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class HstsConfig(AbstractModel):
    r"""HSTS configuration

    """

    def __init__(self):
        r"""
        :param _Switch: on or off
        :type Switch: str
        :param _MaxAge: Validity period, in seconds
        :type MaxAge: int
        :param _IncludeSubDomains: on or off
        :type IncludeSubDomains: str
        :param _Preload: on or off
        :type Preload: str
        """
        self._Switch = None
        self._MaxAge = None
        self._IncludeSubDomains = None
        self._Preload = None

    @property
    def Switch(self):
        r"""on or off
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch

    @property
    def MaxAge(self):
        r"""Validity period, in seconds
        :rtype: int
        """
        return self._MaxAge

    @MaxAge.setter
    def MaxAge(self, MaxAge):
        self._MaxAge = MaxAge

    @property
    def IncludeSubDomains(self):
        r"""on or off
        :rtype: str
        """
        return self._IncludeSubDomains

    @IncludeSubDomains.setter
    def IncludeSubDomains(self, IncludeSubDomains):
        self._IncludeSubDomains = IncludeSubDomains

    @property
    def Preload(self):
        r"""on or off
        :rtype: str
        """
        return self._Preload

    @Preload.setter
    def Preload(self, Preload):
        self._Preload = Preload


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        self._MaxAge = params.get("MaxAge")
        self._IncludeSubDomains = params.get("IncludeSubDomains")
        self._Preload = params.get("Preload")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KVBindingItem(AbstractModel):
    r"""Binding relationship between a KV namespace and a project.

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>Namespace ID</p>
        :type NamespaceId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _VarName: <p>Name of the variable bound to this namespace in the project.</p>
        :type VarName: str
        """
        self._NamespaceId = None
        self._ProjectId = None
        self._VarName = None

    @property
    def NamespaceId(self):
        r"""<p>Namespace ID</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def VarName(self):
        r"""<p>Name of the variable bound to this namespace in the project.</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class KVNamespaceItem(AbstractModel):
    r"""KV namespace metadata.

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>Namespace ID.</p>
        :type NamespaceId: str
        :param _Name: <p>Namespace name.</p>
        :type Name: str
        """
        self._NamespaceId = None
        self._Name = None

    @property
    def NamespaceId(self):
        r"""<p>Namespace ID.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Name(self):
        r"""<p>Namespace name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class L7AnalysisDataItem(AbstractModel):
    r"""L7 or edge function time series data block

    """

    def __init__(self):
        r"""
        :param _TypeValue: <p>List of time series data for each metric</p>
        :type TypeValue: list of MetricTypeValue
        """
        self._TypeValue = None

    @property
    def TypeValue(self):
        r"""<p>List of time series data for each metric</p>
        :rtype: list of MetricTypeValue
        """
        return self._TypeValue

    @TypeValue.setter
    def TypeValue(self, TypeValue):
        self._TypeValue = TypeValue


    def _deserialize(self, params):
        if params.get("TypeValue") is not None:
            self._TypeValue = []
            for item in params.get("TypeValue"):
                obj = MetricTypeValue()
                obj._deserialize(item)
                self._TypeValue.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MetricTypeValue(AbstractModel):
    r"""Single-metric time series and summary statistics

    """

    def __init__(self):
        r"""
        :param _MetricName: <p>Metric name.</p>
        :type MetricName: str
        :param _Sum: <p>Cumulative value over the interval.</p>
        :type Sum: float
        :param _Max: <p>Maximum value over the interval.</p>
        :type Max: float
        :param _Avg: <p>Average value over the interval.</p>
        :type Avg: float
        :param _Detail: <p>Time series data points.</p>
        :type Detail: list of TimingDetail
        """
        self._MetricName = None
        self._Sum = None
        self._Max = None
        self._Avg = None
        self._Detail = None

    @property
    def MetricName(self):
        r"""<p>Metric name.</p>
        :rtype: str
        """
        return self._MetricName

    @MetricName.setter
    def MetricName(self, MetricName):
        self._MetricName = MetricName

    @property
    def Sum(self):
        r"""<p>Cumulative value over the interval.</p>
        :rtype: float
        """
        return self._Sum

    @Sum.setter
    def Sum(self, Sum):
        self._Sum = Sum

    @property
    def Max(self):
        r"""<p>Maximum value over the interval.</p>
        :rtype: float
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max

    @property
    def Avg(self):
        r"""<p>Average value over the interval.</p>
        :rtype: float
        """
        return self._Avg

    @Avg.setter
    def Avg(self, Avg):
        self._Avg = Avg

    @property
    def Detail(self):
        r"""<p>Time series data points.</p>
        :rtype: list of TimingDetail
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail


    def _deserialize(self, params):
        self._MetricName = params.get("MetricName")
        self._Sum = params.get("Sum")
        self._Max = params.get("Max")
        self._Avg = params.get("Avg")
        if params.get("Detail") is not None:
            self._Detail = []
            for item in params.get("Detail"):
                obj = TimingDetail()
                obj._deserialize(item)
                self._Detail.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MiddlewareScript(AbstractModel):
    r"""Platform middleware

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        :param _FileName: <p>Middleware file name.</p>
        :type FileName: str
        :param _FileSize: <p>Middleware file size.</p>
        :type FileSize: int
        :param _ModifiedOn: <p>Last upload time.</p>
        :type ModifiedOn: str
        :param _Published: <p>Middleware activation status.</p>
        :type Published: bool
        """
        self._ZoneId = None
        self._FileName = None
        self._FileSize = None
        self._ModifiedOn = None
        self._Published = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>Middleware file name.</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileSize(self):
        r"""<p>Middleware file size.</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize

    @property
    def ModifiedOn(self):
        r"""<p>Last upload time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def Published(self):
        r"""<p>Middleware activation status.</p>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._FileSize = params.get("FileSize")
        self._ModifiedOn = params.get("ModifiedOn")
        self._Published = params.get("Published")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDatabaseBindingRequest(AbstractModel):
    r"""ModifyDatabaseBinding request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID.</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID.</p>
        :type ProjectId: str
        :param _Alias: <p>Environment variable prefix, which must start with a letter and can contain only letters, digits, and underscores. It can contain up to 63 characters and must be unique within a project.</p><p>New environment variable prefix. ^[A-Za-z][A-Za-z0-9_]{0,62}$, unique within a project.</p>
        :type Alias: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-hosted PostgreSQL database.</p><p>Database ID.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Environment variable prefix, which must start with a letter and can contain only letters, digits, and underscores. It can contain up to 63 characters and must be unique within a project.</p><p>New environment variable prefix. ^[A-Za-z][A-Za-z0-9_]{0,62}$, unique within a project.</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDatabaseBindingResponse(AbstractModel):
    r"""ModifyDatabaseBinding response structure.

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>Binding record ID, starting with pgbind-.</p><p>Binding record ID.</p>
        :type BindingId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database.</p><p>Database ID.</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID.</p>
        :type ProjectId: str
        :param _Alias: <p>Prefix of the bound environment variable.</p><p>Alias.</p>
        :type Alias: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._Alias = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>Binding record ID, starting with pgbind-.</p><p>Binding record ID.</p>
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database.</p><p>Database ID.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Alias(self):
        r"""<p>Prefix of the bound environment variable.</p><p>Alias.</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._Alias = params.get("Alias")
        self._RequestId = params.get("RequestId")


class ModifyDomainHttpConfigRequest(AbstractModel):
    r"""ModifyDomainHttpConfig request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _Domain: <p>Domain name whose HTTP configuration is to be modified</p>
        :type Domain: str
        :param _Ipv6: <p>IPv6 switch</p>
        :type Ipv6: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _Http2: <p>HTTP/2 switch</p>
        :type Http2: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _OcspStapling: <p>OCSP stapling switch</p>
        :type OcspStapling: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _ForceRedirect: <p>Forced HTTPS redirect</p>
        :type ForceRedirect: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        :param _Hsts: <p>HSTS configuration</p>
        :type Hsts: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        self._ZoneId = None
        self._Domain = None
        self._Ipv6 = None
        self._Http2 = None
        self._OcspStapling = None
        self._ForceRedirect = None
        self._Hsts = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Domain(self):
        r"""<p>Domain name whose HTTP configuration is to be modified</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Ipv6(self):
        r"""<p>IPv6 switch</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Ipv6

    @Ipv6.setter
    def Ipv6(self, Ipv6):
        self._Ipv6 = Ipv6

    @property
    def Http2(self):
        r"""<p>HTTP/2 switch</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Http2

    @Http2.setter
    def Http2(self, Http2):
        self._Http2 = Http2

    @property
    def OcspStapling(self):
        r"""<p>OCSP stapling switch</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._OcspStapling

    @OcspStapling.setter
    def OcspStapling(self, OcspStapling):
        self._OcspStapling = OcspStapling

    @property
    def ForceRedirect(self):
        r"""<p>Forced HTTPS redirect</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        """
        return self._ForceRedirect

    @ForceRedirect.setter
    def ForceRedirect(self, ForceRedirect):
        self._ForceRedirect = ForceRedirect

    @property
    def Hsts(self):
        r"""<p>HSTS configuration</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        return self._Hsts

    @Hsts.setter
    def Hsts(self, Hsts):
        self._Hsts = Hsts


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._Domain = params.get("Domain")
        if params.get("Ipv6") is not None:
            self._Ipv6 = SwitchConfig()
            self._Ipv6._deserialize(params.get("Ipv6"))
        if params.get("Http2") is not None:
            self._Http2 = SwitchConfig()
            self._Http2._deserialize(params.get("Http2"))
        if params.get("OcspStapling") is not None:
            self._OcspStapling = SwitchConfig()
            self._OcspStapling._deserialize(params.get("OcspStapling"))
        if params.get("ForceRedirect") is not None:
            self._ForceRedirect = ForceRedirectConfig()
            self._ForceRedirect._deserialize(params.get("ForceRedirect"))
        if params.get("Hsts") is not None:
            self._Hsts = HstsConfig()
            self._Hsts._deserialize(params.get("Hsts"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDomainHttpConfigResponse(AbstractModel):
    r"""ModifyDomainHttpConfig response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyEnvironmentRequest(AbstractModel):
    r"""ModifyEnvironment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Slug: <p>ID of the environment to modify (case-insensitive). Valid values for built-in environments: Production and Preview.</p>
        :type Slug: str
        :param _Name: <p>Environment name, 2–32 characters. Built-in environments cannot be modified.</p>
        :type Name: str
        :param _Branches: <p>List of associated Git branch rules. glob wildcards are supported, and each rule can contain up to 255 characters. Passing this parameter replaces the entire list, and the rules cannot overlap with those of other environments in the project.</p>
        :type Branches: list of str
        :param _AutoDeploy: <p>Indicates whether to automatically deploy when associated branches are pushed. This parameter does not take effect for the Production environment.</p>
        :type AutoDeploy: bool
        :param _EnvVars: <p>Environment-specific environment variables. If not passed, the existing variables remain unchanged. If passed (including an empty array), all variables are replaced: Variables not in the list are deleted, and new keys are added.</p>
        :type EnvVars: list of EnvironmentVariableInput
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Slug = None
        self._Name = None
        self._Branches = None
        self._AutoDeploy = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Slug(self):
        r"""<p>ID of the environment to modify (case-insensitive). Valid values for built-in environments: Production and Preview.</p>
        :rtype: str
        """
        return self._Slug

    @Slug.setter
    def Slug(self, Slug):
        self._Slug = Slug

    @property
    def Name(self):
        r"""<p>Environment name, 2–32 characters. Built-in environments cannot be modified.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Branches(self):
        r"""<p>List of associated Git branch rules. glob wildcards are supported, and each rule can contain up to 255 characters. Passing this parameter replaces the entire list, and the rules cannot overlap with those of other environments in the project.</p>
        :rtype: list of str
        """
        return self._Branches

    @Branches.setter
    def Branches(self, Branches):
        self._Branches = Branches

    @property
    def AutoDeploy(self):
        r"""<p>Indicates whether to automatically deploy when associated branches are pushed. This parameter does not take effect for the Production environment.</p>
        :rtype: bool
        """
        return self._AutoDeploy

    @AutoDeploy.setter
    def AutoDeploy(self, AutoDeploy):
        self._AutoDeploy = AutoDeploy

    @property
    def EnvVars(self):
        r"""<p>Environment-specific environment variables. If not passed, the existing variables remain unchanged. If passed (including an empty array), all variables are replaced: Variables not in the list are deleted, and new keys are added.</p>
        :rtype: list of EnvironmentVariableInput
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Slug = params.get("Slug")
        self._Name = params.get("Name")
        self._Branches = params.get("Branches")
        self._AutoDeploy = params.get("AutoDeploy")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvironmentVariableInput()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEnvironmentResponse(AbstractModel):
    r"""ModifyEnvironment response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyEventSubscriptionsRequest(AbstractModel):
    r"""ModifyEventSubscriptions request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _SubscriptionId: <p>ID of the subscription to modify, that is, the SubscriptionId returned by CreateEventSubscriptions / DescribeEventSubscriptions.</p>
        :type SubscriptionId: str
        :param _ProjectIds: <p>List of subscribed project IDs. Each ID is 6 to 64 characters in length. If specified, the existing list is replaced as a whole. If not specified, the list remains unchanged.</p>
        :type ProjectIds: list of str
        :param _EventTypes: <p>List of subscribed event types. If specified, at least one event type is required and the existing list is replaced as a whole. If not specified, the list remains unchanged. Valid values: deployment.created (deployment created), deployment.building (deployment building), deployment.succeeded (deployment succeeded), deployment.failed (deployment failed), deployment.promoted (deployment promoted), project.created (project created), project.deleted (project deleted), project.updated (project updated), domain.added (domain added), domain.verified (domain verified), domain.ssl.issued (domain certificate issued).</p>
        :type EventTypes: list of str
        :param _TargetUrl: <p>Webhook push URL, up to 500 characters. If not specified, it remains unchanged.</p>
        :type TargetUrl: str
        :param _WebhookToken: <p>Webhook authentication Token, 8 to 128 characters in length. If not specified, it remains unchanged.</p>
        :type WebhookToken: str
        :param _IsActive: <p>Whether to enable the subscription. If not specified, it remains unchanged.</p>
        :type IsActive: bool
        """
        self._ZoneId = None
        self._SubscriptionId = None
        self._ProjectIds = None
        self._EventTypes = None
        self._TargetUrl = None
        self._WebhookToken = None
        self._IsActive = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def SubscriptionId(self):
        r"""<p>ID of the subscription to modify, that is, the SubscriptionId returned by CreateEventSubscriptions / DescribeEventSubscriptions.</p>
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def ProjectIds(self):
        r"""<p>List of subscribed project IDs. Each ID is 6 to 64 characters in length. If specified, the existing list is replaced as a whole. If not specified, the list remains unchanged.</p>
        :rtype: list of str
        """
        return self._ProjectIds

    @ProjectIds.setter
    def ProjectIds(self, ProjectIds):
        self._ProjectIds = ProjectIds

    @property
    def EventTypes(self):
        r"""<p>List of subscribed event types. If specified, at least one event type is required and the existing list is replaced as a whole. If not specified, the list remains unchanged. Valid values: deployment.created (deployment created), deployment.building (deployment building), deployment.succeeded (deployment succeeded), deployment.failed (deployment failed), deployment.promoted (deployment promoted), project.created (project created), project.deleted (project deleted), project.updated (project updated), domain.added (domain added), domain.verified (domain verified), domain.ssl.issued (domain certificate issued).</p>
        :rtype: list of str
        """
        return self._EventTypes

    @EventTypes.setter
    def EventTypes(self, EventTypes):
        self._EventTypes = EventTypes

    @property
    def TargetUrl(self):
        r"""<p>Webhook push URL, up to 500 characters. If not specified, it remains unchanged.</p>
        :rtype: str
        """
        return self._TargetUrl

    @TargetUrl.setter
    def TargetUrl(self, TargetUrl):
        self._TargetUrl = TargetUrl

    @property
    def WebhookToken(self):
        r"""<p>Webhook authentication Token, 8 to 128 characters in length. If not specified, it remains unchanged.</p>
        :rtype: str
        """
        return self._WebhookToken

    @WebhookToken.setter
    def WebhookToken(self, WebhookToken):
        self._WebhookToken = WebhookToken

    @property
    def IsActive(self):
        r"""<p>Whether to enable the subscription. If not specified, it remains unchanged.</p>
        :rtype: bool
        """
        return self._IsActive

    @IsActive.setter
    def IsActive(self, IsActive):
        self._IsActive = IsActive


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._SubscriptionId = params.get("SubscriptionId")
        self._ProjectIds = params.get("ProjectIds")
        self._EventTypes = params.get("EventTypes")
        self._TargetUrl = params.get("TargetUrl")
        self._WebhookToken = params.get("WebhookToken")
        self._IsActive = params.get("IsActive")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEventSubscriptionsResponse(AbstractModel):
    r"""ModifyEventSubscriptions response structure.

    """

    def __init__(self):
        r"""
        :param _SubscriptionId: <p>ID of the modified subscription.</p>
        :type SubscriptionId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SubscriptionId = None
        self._RequestId = None

    @property
    def SubscriptionId(self):
        r"""<p>ID of the modified subscription.</p>
        :rtype: str
        """
        return self._SubscriptionId

    @SubscriptionId.setter
    def SubscriptionId(self, SubscriptionId):
        self._SubscriptionId = SubscriptionId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SubscriptionId = params.get("SubscriptionId")
        self._RequestId = params.get("RequestId")


class ModifyPlatformMiddlewareEnvsRequest(AbstractModel):
    r"""ModifyPlatformMiddlewareEnvs request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :type ZoneId: str
        :param _Envs: Complete list of target environment variables, with a maximum of 64 entries. Pass an empty array to clear all variables.
        :type Envs: list of PlatformMiddlewareEnvItem
        """
        self._ZoneId = None
        self._Envs = None

    @property
    def ZoneId(self):
        r"""Site ID. It must be explicitly specified and contain at least one non-whitespace character.
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Envs(self):
        r"""Complete list of target environment variables, with a maximum of 64 entries. Pass an empty array to clear all variables.
        :rtype: list of PlatformMiddlewareEnvItem
        """
        return self._Envs

    @Envs.setter
    def Envs(self, Envs):
        self._Envs = Envs


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        if params.get("Envs") is not None:
            self._Envs = []
            for item in params.get("Envs"):
                obj = PlatformMiddlewareEnvItem()
                obj._deserialize(item)
                self._Envs.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareEnvsResponse(AbstractModel):
    r"""ModifyPlatformMiddlewareEnvs response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyPlatformMiddlewareKvBindsRequest(AbstractModel):
    r"""ModifyPlatformMiddlewareKvBinds request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _Binds: <p>Complete list of target bindings; Pass an empty array to clear all bindings.</p>
        :type Binds: list of PlatformMiddlewareKvBindItem
        """
        self._ZoneId = None
        self._Binds = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Binds(self):
        r"""<p>Complete list of target bindings; Pass an empty array to clear all bindings.</p>
        :rtype: list of PlatformMiddlewareKvBindItem
        """
        return self._Binds

    @Binds.setter
    def Binds(self, Binds):
        self._Binds = Binds


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        if params.get("Binds") is not None:
            self._Binds = []
            for item in params.get("Binds"):
                obj = PlatformMiddlewareKvBindItem()
                obj._deserialize(item)
                self._Binds.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareKvBindsResponse(AbstractModel):
    r"""ModifyPlatformMiddlewareKvBinds response structure.

    """

    def __init__(self):
        r"""
        :param _Binds: <p>Complete binding list.</p>
        :type Binds: list of PlatformMiddlewareKvBind
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Binds = None
        self._RequestId = None

    @property
    def Binds(self):
        r"""<p>Complete binding list.</p>
        :rtype: list of PlatformMiddlewareKvBind
        """
        return self._Binds

    @Binds.setter
    def Binds(self, Binds):
        self._Binds = Binds

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Binds") is not None:
            self._Binds = []
            for item in params.get("Binds"):
                obj = PlatformMiddlewareKvBind()
                obj._deserialize(item)
                self._Binds.append(obj)
        self._RequestId = params.get("RequestId")


class ModifyPlatformMiddlewareRequest(AbstractModel):
    r"""ModifyPlatformMiddleware request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        :param _FileName: <p>Name of the uploaded middleware file.</p>
        :type FileName: str
        :param _SourceKey: <p>SourceKey returned by DescribePlatformMiddlewareToken.<br>Before calling this API, make sure to query the COS temporary key using the above API and then upload the middleware content to the platform COS bucket.</p>
        :type SourceKey: str
        """
        self._ZoneId = None
        self._FileName = None
        self._SourceKey = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>Name of the uploaded middleware file.</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def SourceKey(self):
        r"""<p>SourceKey returned by DescribePlatformMiddlewareToken.<br>Before calling this API, make sure to query the COS temporary key using the above API and then upload the middleware content to the platform COS bucket.</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._SourceKey = params.get("SourceKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyPlatformMiddlewareResponse(AbstractModel):
    r"""ModifyPlatformMiddleware response structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID.</p>
        :type ZoneId: str
        :param _FileName: <p>Name of the uploaded middleware file.</p>
        :type FileName: str
        :param _FileSize: <p>File size.</p>
        :type FileSize: int
        :param _ModifiedOn: <p>Last upload time.</p>
        :type ModifiedOn: str
        :param _Published: <p>Status of the platform middleware.</p><p>Valid values:</p><ul><li>true: effective</li><li>false: not effective</li></ul>
        :type Published: bool
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ZoneId = None
        self._FileName = None
        self._FileSize = None
        self._ModifiedOn = None
        self._Published = None
        self._RequestId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def FileName(self):
        r"""<p>Name of the uploaded middleware file.</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileSize(self):
        r"""<p>File size.</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize

    @property
    def ModifiedOn(self):
        r"""<p>Last upload time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def Published(self):
        r"""<p>Status of the platform middleware.</p><p>Valid values:</p><ul><li>true: effective</li><li>false: not effective</li></ul>
        :rtype: bool
        """
        return self._Published

    @Published.setter
    def Published(self, Published):
        self._Published = Published

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._FileName = params.get("FileName")
        self._FileSize = params.get("FileSize")
        self._ModifiedOn = params.get("ModifiedOn")
        self._Published = params.get("Published")
        self._RequestId = params.get("RequestId")


class ModifyProjectEnvsRequest(AbstractModel):
    r"""ModifyProjectEnvs request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _EnvVars: <p>Environment variables to write.</p>
        :type EnvVars: list of EnvVar
        """
        self._ZoneId = None
        self._ProjectId = None
        self._EnvVars = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def EnvVars(self):
        r"""<p>Environment variables to write.</p>
        :rtype: list of EnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = EnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProjectEnvsResponse(AbstractModel):
    r"""ModifyProjectEnvs response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyProjectRequest(AbstractModel):
    r"""ModifyProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID.</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Name: <p>Project name.</p>
        :type Name: str
        :param _RootDir: <p>Project root directory.</p>
        :type RootDir: str
        :param _OutputDir: <p>Build artifact directory.</p>
        :type OutputDir: str
        :param _BuildCmd: <p>Build command.</p>
        :type BuildCmd: str
        :param _InstallCmd: <p>Install command.</p>
        :type InstallCmd: str
        :param _Framework: <p>Framework.</p>
        :type Framework: str
        :param _CoverUrl: <p>Cover URL.</p>
        :type CoverUrl: str
        :param _NodeJsVersion: <p>Node.js version.</p>
        :type NodeJsVersion: str
        :param _BuildMachine: <p>Build specification.</p><p>Valid values:</p><ul><li>standard: 4C6G, the default specification, available for all plans.</li><li>enhanced: 8C14G, available for Pro and higher plans. If declared in a lower plan, it is processed as standard and a prompt to upgrade is displayed.</li></ul>
        :type BuildMachine: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Name = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._CoverUrl = None
        self._NodeJsVersion = None
        self._BuildMachine = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>Project name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def RootDir(self):
        r"""<p>Project root directory.</p>
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>Build artifact directory.</p>
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>Build command.</p>
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>Install command.</p>
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>Framework.</p>
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def CoverUrl(self):
        r"""<p>Cover URL.</p>
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def NodeJsVersion(self):
        r"""<p>Node.js version.</p>
        :rtype: str
        """
        return self._NodeJsVersion

    @NodeJsVersion.setter
    def NodeJsVersion(self, NodeJsVersion):
        self._NodeJsVersion = NodeJsVersion

    @property
    def BuildMachine(self):
        r"""<p>Build specification.</p><p>Valid values:</p><ul><li>standard: 4C6G, the default specification, available for all plans.</li><li>enhanced: 8C14G, available for Pro and higher plans. If declared in a lower plan, it is processed as standard and a prompt to upgrade is displayed.</li></ul>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._CoverUrl = params.get("CoverUrl")
        self._NodeJsVersion = params.get("NodeJsVersion")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProjectResponse(AbstractModel):
    r"""ModifyProject response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ModifyZoneCustomDomainEnvRequest(AbstractModel):
    r"""ModifyZoneCustomDomainEnv request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _Domain: <p>Domain name</p>
        :type Domain: str
        :param _Env: <p>Target environment slug</p>
        :type Env: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._Domain = None
        self._Env = None

    @property
    def ZoneId(self):
        r"""<p>Site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Domain(self):
        r"""<p>Domain name</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>Target environment slug</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyZoneCustomDomainEnvResponse(AbstractModel):
    r"""ModifyZoneCustomDomainEnv response structure.

    """

    def __init__(self):
        r"""
        :param _Domain: <p>Domain name.</p>
        :type Domain: str
        :param _Env: <p>slug of the environment after switching.</p>
        :type Env: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Domain = None
        self._Env = None
        self._RequestId = None

    @property
    def Domain(self):
        r"""<p>Domain name.</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Env(self):
        r"""<p>slug of the environment after switching.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._Env = params.get("Env")
        self._RequestId = params.get("RequestId")


class NsVerification(AbstractModel):
    r"""NS ownership verification information. Makers is currently always null.

    """

    def __init__(self):
        r"""
        :param _NameServers: <p>NS server.</p>
        :type NameServers: list of str
        """
        self._NameServers = None

    @property
    def NameServers(self):
        r"""<p>NS server.</p>
        :rtype: list of str
        """
        return self._NameServers

    @NameServers.setter
    def NameServers(self, NameServers):
        self._NameServers = NameServers


    def _deserialize(self, params):
        self._NameServers = params.get("NameServers")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OwnershipVerification(AbstractModel):
    r"""Domain ownership verification information

    """

    def __init__(self):
        r"""
        :param _DnsVerification: <p>DNS verification</p>
        :type DnsVerification: :class:`tencentcloud.makers.v20261113.models.DnsVerification`
        :param _FileVerification: <p>File verification</p>
        :type FileVerification: :class:`tencentcloud.makers.v20261113.models.FileVerification`
        :param _NsVerification: <p>NS verification</p>
        :type NsVerification: :class:`tencentcloud.makers.v20261113.models.NsVerification`
        """
        self._DnsVerification = None
        self._FileVerification = None
        self._NsVerification = None

    @property
    def DnsVerification(self):
        r"""<p>DNS verification</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.DnsVerification`
        """
        return self._DnsVerification

    @DnsVerification.setter
    def DnsVerification(self, DnsVerification):
        self._DnsVerification = DnsVerification

    @property
    def FileVerification(self):
        r"""<p>File verification</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.FileVerification`
        """
        return self._FileVerification

    @FileVerification.setter
    def FileVerification(self, FileVerification):
        self._FileVerification = FileVerification

    @property
    def NsVerification(self):
        r"""<p>NS verification</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.NsVerification`
        """
        return self._NsVerification

    @NsVerification.setter
    def NsVerification(self, NsVerification):
        self._NsVerification = NsVerification


    def _deserialize(self, params):
        if params.get("DnsVerification") is not None:
            self._DnsVerification = DnsVerification()
            self._DnsVerification._deserialize(params.get("DnsVerification"))
        if params.get("FileVerification") is not None:
            self._FileVerification = FileVerification()
            self._FileVerification._deserialize(params.get("FileVerification"))
        if params.get("NsVerification") is not None:
            self._NsVerification = NsVerification()
            self._NsVerification._deserialize(params.get("NsVerification"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareEnvItem(AbstractModel):
    r"""Saved item of the platform request middleware environment variable

    """

    def __init__(self):
        r"""
        :param _Key: <p>Variable name, consisting of 1–63 letters, digits, and underscores, and cannot start with a digit.</p>
        :type Key: str
        :param _Value: <p>Variable value. Required and non-empty for plaintext; required for creating encrypted variables, and can be omitted or left empty when updating to keep the original ciphertext. A single value can be up to 5 KB (UTF-8 bytes).</p>
        :type Value: str
        :param _IsSecret: <p>Indicates whether to store the variable in encrypted form. This cannot be modified after creation. To change it, delete the variable and create it again with the new type.</p>
        :type IsSecret: bool
        :param _SourceKey: <p>When renaming an encrypted variable, enter the original variable name to keep the original ciphertext.</p>
        :type SourceKey: str
        """
        self._Key = None
        self._Value = None
        self._IsSecret = None
        self._SourceKey = None

    @property
    def Key(self):
        r"""<p>Variable name, consisting of 1–63 letters, digits, and underscores, and cannot start with a digit.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Variable value. Required and non-empty for plaintext; required for creating encrypted variables, and can be omitted or left empty when updating to keep the original ciphertext. A single value can be up to 5 KB (UTF-8 bytes).</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def IsSecret(self):
        r"""<p>Indicates whether to store the variable in encrypted form. This cannot be modified after creation. To change it, delete the variable and create it again with the new type.</p>
        :rtype: bool
        """
        return self._IsSecret

    @IsSecret.setter
    def IsSecret(self, IsSecret):
        self._IsSecret = IsSecret

    @property
    def SourceKey(self):
        r"""<p>When renaming an encrypted variable, enter the original variable name to keep the original ciphertext.</p>
        :rtype: str
        """
        return self._SourceKey

    @SourceKey.setter
    def SourceKey(self, SourceKey):
        self._SourceKey = SourceKey


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        self._IsSecret = params.get("IsSecret")
        self._SourceKey = params.get("SourceKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareKvBind(AbstractModel):
    r"""KV namespace binding of the platform request middleware

    """

    def __init__(self):
        r"""
        :param _Id: <p>Binding record ID.</p>
        :type Id: str
        :param _ZoneId: <p>ID of the site to which it belongs.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>Namespace ID, which is the same as OeKvNsId in other KV APIs.</p>
        :type NamespaceId: str
        :param _VarName: <p>Global variable name used in scripts.</p>
        :type VarName: str
        :param _Namespace: <p>Namespace name.</p>
        :type Namespace: str
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Last modified time.</p>
        :type ModifiedOn: str
        """
        self._Id = None
        self._ZoneId = None
        self._NamespaceId = None
        self._VarName = None
        self._Namespace = None
        self._CreatedOn = None
        self._ModifiedOn = None

    @property
    def Id(self):
        r"""<p>Binding record ID.</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def ZoneId(self):
        r"""<p>ID of the site to which it belongs.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>Namespace ID, which is the same as OeKvNsId in other KV APIs.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def VarName(self):
        r"""<p>Global variable name used in scripts.</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName

    @property
    def Namespace(self):
        r"""<p>Namespace name.</p>
        :rtype: str
        """
        return self._Namespace

    @Namespace.setter
    def Namespace(self, Namespace):
        self._Namespace = Namespace

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Last modified time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._VarName = params.get("VarName")
        self._Namespace = params.get("Namespace")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlatformMiddlewareKvBindItem(AbstractModel):
    r"""Saved item of the platform request middleware KV binding

    """

    def __init__(self):
        r"""
        :param _NamespaceId: <p>KV namespace ID of the site, used to specify the namespace associated with the request middleware KV binding.</p>
        :type NamespaceId: str
        :param _VarName: <p>Global variable name used in scripts. It cannot be MAKERS_KV_CACHE.</p>
        :type VarName: str
        """
        self._NamespaceId = None
        self._VarName = None

    @property
    def NamespaceId(self):
        r"""<p>KV namespace ID of the site, used to specify the namespace associated with the request middleware KV binding.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def VarName(self):
        r"""<p>Global variable name used in scripts. It cannot be MAKERS_KV_CACHE.</p>
        :rtype: str
        """
        return self._VarName

    @VarName.setter
    def VarName(self, VarName):
        self._VarName = VarName


    def _deserialize(self, params):
        self._NamespaceId = params.get("NamespaceId")
        self._VarName = params.get("VarName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Project(AbstractModel):
    r"""Project. The fields are consistent with the actual response of DescribeProjects.

    """

    def __init__(self):
        r"""
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Name: <p>Project name.</p>
        :type Name: str
        :param _Status: <p>Project status. Valid values: Normal, Ban, Unlink, Process, Pending, and Offline.</p>
        :type Status: str
        :param _ZoneId: <p>Site ID.</p>
        :type ZoneId: str
        :param _Area: <p>Acceleration region. Valid values: mainland, overseas, and global.</p>
        :type Area: str
        :param _Provider: <p>Code source. Valid values: Github, Gitee, Coding, Upload, Gitlab, Bitbucket, and Cnb.</p>
        :type Provider: str
        :param _Channel: <p>Creation source. Valid values: Template, Custom, CLI, and Guest.</p>
        :type Channel: str
        :param _PresetDomain: <p>Preset domain name.</p>
        :type PresetDomain: str
        :param _PresetDomainStatus: <p>Preset domain name status.</p>
        :type PresetDomainStatus: str
        :param _RootDir: <p>Project root directory.</p>
        :type RootDir: str
        :param _OutputDir: <p>Build artifact directory.</p>
        :type OutputDir: str
        :param _BuildCmd: <p>Build command.</p>
        :type BuildCmd: str
        :param _InstallCmd: <p>Install command.</p>
        :type InstallCmd: str
        :param _Framework: <p>Framework.</p>
        :type Framework: str
        :param _NodejsVersion: <p>Node.js version.</p>
        :type NodejsVersion: str
        :param _RepoUrl: <p>Repository URL.</p>
        :type RepoUrl: str
        :param _RepoOwner: <p>Repository owner.</p>
        :type RepoOwner: str
        :param _RepoName: <p>Repository name.</p>
        :type RepoName: str
        :param _RepoBranch: <p>Production branch.</p>
        :type RepoBranch: str
        :param _RepoPreBranches: <p>Preview branch.</p>
        :type RepoPreBranches: list of str
        :param _Regions: <p>Deployment region.</p>
        :type Regions: :class:`tencentcloud.makers.v20261113.models.Regions`
        :param _EnvVars: <p>Environment variable.</p>
        :type EnvVars: list of ProjectEnvVar
        :param _CustomDomains: <p>Custom domain.</p>
        :type CustomDomains: list of CustomDomainItem
        :param _Deployment: <p>Latest deployment.</p>
        :type Deployment: :class:`tencentcloud.makers.v20261113.models.ProjectDeployment`
        :param _IsAgent: <p>Whether it is an Agent project. 1: Yes; 0: No.</p>
        :type IsAgent: int
        :param _AgentFramework: <p>Agent framework. This field is empty for non-Agent projects.</p>
        :type AgentFramework: str
        :param _IsTld: <p>Whether a user-level wildcard domain is matched. 1: Yes; 0: No.</p>
        :type IsTld: int
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Update time.</p>
        :type ModifiedOn: str
        :param _BuildMachine: <p>Build specification customer contract.</p><p>Enumeration values:</p><ul><li>standard: 4C6G, default tier, available for all plans.</li><li>enhanced: 8C14G, available for Pro and higher plans. If declared in a lower-tier plan, it is processed as standard and a prompt to upgrade is displayed.</li></ul><p>Default value: standard.</p>
        :type BuildMachine: str
        """
        self._ProjectId = None
        self._Name = None
        self._Status = None
        self._ZoneId = None
        self._Area = None
        self._Provider = None
        self._Channel = None
        self._PresetDomain = None
        self._PresetDomainStatus = None
        self._RootDir = None
        self._OutputDir = None
        self._BuildCmd = None
        self._InstallCmd = None
        self._Framework = None
        self._NodejsVersion = None
        self._RepoUrl = None
        self._RepoOwner = None
        self._RepoName = None
        self._RepoBranch = None
        self._RepoPreBranches = None
        self._Regions = None
        self._EnvVars = None
        self._CustomDomains = None
        self._Deployment = None
        self._IsAgent = None
        self._AgentFramework = None
        self._IsTld = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._BuildMachine = None

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Name(self):
        r"""<p>Project name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""<p>Project status. Valid values: Normal, Ban, Unlink, Process, Pending, and Offline.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ZoneId(self):
        r"""<p>Site ID.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Area(self):
        r"""<p>Acceleration region. Valid values: mainland, overseas, and global.</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def Provider(self):
        r"""<p>Code source. Valid values: Github, Gitee, Coding, Upload, Gitlab, Bitbucket, and Cnb.</p>
        :rtype: str
        """
        return self._Provider

    @Provider.setter
    def Provider(self, Provider):
        self._Provider = Provider

    @property
    def Channel(self):
        r"""<p>Creation source. Valid values: Template, Custom, CLI, and Guest.</p>
        :rtype: str
        """
        return self._Channel

    @Channel.setter
    def Channel(self, Channel):
        self._Channel = Channel

    @property
    def PresetDomain(self):
        r"""<p>Preset domain name.</p>
        :rtype: str
        """
        return self._PresetDomain

    @PresetDomain.setter
    def PresetDomain(self, PresetDomain):
        self._PresetDomain = PresetDomain

    @property
    def PresetDomainStatus(self):
        r"""<p>Preset domain name status.</p>
        :rtype: str
        """
        return self._PresetDomainStatus

    @PresetDomainStatus.setter
    def PresetDomainStatus(self, PresetDomainStatus):
        self._PresetDomainStatus = PresetDomainStatus

    @property
    def RootDir(self):
        r"""<p>Project root directory.</p>
        :rtype: str
        """
        return self._RootDir

    @RootDir.setter
    def RootDir(self, RootDir):
        self._RootDir = RootDir

    @property
    def OutputDir(self):
        r"""<p>Build artifact directory.</p>
        :rtype: str
        """
        return self._OutputDir

    @OutputDir.setter
    def OutputDir(self, OutputDir):
        self._OutputDir = OutputDir

    @property
    def BuildCmd(self):
        r"""<p>Build command.</p>
        :rtype: str
        """
        return self._BuildCmd

    @BuildCmd.setter
    def BuildCmd(self, BuildCmd):
        self._BuildCmd = BuildCmd

    @property
    def InstallCmd(self):
        r"""<p>Install command.</p>
        :rtype: str
        """
        return self._InstallCmd

    @InstallCmd.setter
    def InstallCmd(self, InstallCmd):
        self._InstallCmd = InstallCmd

    @property
    def Framework(self):
        r"""<p>Framework.</p>
        :rtype: str
        """
        return self._Framework

    @Framework.setter
    def Framework(self, Framework):
        self._Framework = Framework

    @property
    def NodejsVersion(self):
        r"""<p>Node.js version.</p>
        :rtype: str
        """
        return self._NodejsVersion

    @NodejsVersion.setter
    def NodejsVersion(self, NodejsVersion):
        self._NodejsVersion = NodejsVersion

    @property
    def RepoUrl(self):
        r"""<p>Repository URL.</p>
        :rtype: str
        """
        return self._RepoUrl

    @RepoUrl.setter
    def RepoUrl(self, RepoUrl):
        self._RepoUrl = RepoUrl

    @property
    def RepoOwner(self):
        r"""<p>Repository owner.</p>
        :rtype: str
        """
        return self._RepoOwner

    @RepoOwner.setter
    def RepoOwner(self, RepoOwner):
        self._RepoOwner = RepoOwner

    @property
    def RepoName(self):
        r"""<p>Repository name.</p>
        :rtype: str
        """
        return self._RepoName

    @RepoName.setter
    def RepoName(self, RepoName):
        self._RepoName = RepoName

    @property
    def RepoBranch(self):
        r"""<p>Production branch.</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoPreBranches(self):
        r"""<p>Preview branch.</p>
        :rtype: list of str
        """
        return self._RepoPreBranches

    @RepoPreBranches.setter
    def RepoPreBranches(self, RepoPreBranches):
        self._RepoPreBranches = RepoPreBranches

    @property
    def Regions(self):
        r"""<p>Deployment region.</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.Regions`
        """
        return self._Regions

    @Regions.setter
    def Regions(self, Regions):
        self._Regions = Regions

    @property
    def EnvVars(self):
        r"""<p>Environment variable.</p>
        :rtype: list of ProjectEnvVar
        """
        return self._EnvVars

    @EnvVars.setter
    def EnvVars(self, EnvVars):
        self._EnvVars = EnvVars

    @property
    def CustomDomains(self):
        r"""<p>Custom domain.</p>
        :rtype: list of CustomDomainItem
        """
        return self._CustomDomains

    @CustomDomains.setter
    def CustomDomains(self, CustomDomains):
        self._CustomDomains = CustomDomains

    @property
    def Deployment(self):
        r"""<p>Latest deployment.</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.ProjectDeployment`
        """
        return self._Deployment

    @Deployment.setter
    def Deployment(self, Deployment):
        self._Deployment = Deployment

    @property
    def IsAgent(self):
        r"""<p>Whether it is an Agent project. 1: Yes; 0: No.</p>
        :rtype: int
        """
        return self._IsAgent

    @IsAgent.setter
    def IsAgent(self, IsAgent):
        self._IsAgent = IsAgent

    @property
    def AgentFramework(self):
        r"""<p>Agent framework. This field is empty for non-Agent projects.</p>
        :rtype: str
        """
        return self._AgentFramework

    @AgentFramework.setter
    def AgentFramework(self, AgentFramework):
        self._AgentFramework = AgentFramework

    @property
    def IsTld(self):
        r"""<p>Whether a user-level wildcard domain is matched. 1: Yes; 0: No.</p>
        :rtype: int
        """
        return self._IsTld

    @IsTld.setter
    def IsTld(self, IsTld):
        self._IsTld = IsTld

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Update time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def BuildMachine(self):
        r"""<p>Build specification customer contract.</p><p>Enumeration values:</p><ul><li>standard: 4C6G, default tier, available for all plans.</li><li>enhanced: 8C14G, available for Pro and higher plans. If declared in a lower-tier plan, it is processed as standard and a prompt to upgrade is displayed.</li></ul><p>Default value: standard.</p>
        :rtype: str
        """
        return self._BuildMachine

    @BuildMachine.setter
    def BuildMachine(self, BuildMachine):
        self._BuildMachine = BuildMachine


    def _deserialize(self, params):
        self._ProjectId = params.get("ProjectId")
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._ZoneId = params.get("ZoneId")
        self._Area = params.get("Area")
        self._Provider = params.get("Provider")
        self._Channel = params.get("Channel")
        self._PresetDomain = params.get("PresetDomain")
        self._PresetDomainStatus = params.get("PresetDomainStatus")
        self._RootDir = params.get("RootDir")
        self._OutputDir = params.get("OutputDir")
        self._BuildCmd = params.get("BuildCmd")
        self._InstallCmd = params.get("InstallCmd")
        self._Framework = params.get("Framework")
        self._NodejsVersion = params.get("NodejsVersion")
        self._RepoUrl = params.get("RepoUrl")
        self._RepoOwner = params.get("RepoOwner")
        self._RepoName = params.get("RepoName")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoPreBranches = params.get("RepoPreBranches")
        if params.get("Regions") is not None:
            self._Regions = Regions()
            self._Regions._deserialize(params.get("Regions"))
        if params.get("EnvVars") is not None:
            self._EnvVars = []
            for item in params.get("EnvVars"):
                obj = ProjectEnvVar()
                obj._deserialize(item)
                self._EnvVars.append(obj)
        if params.get("CustomDomains") is not None:
            self._CustomDomains = []
            for item in params.get("CustomDomains"):
                obj = CustomDomainItem()
                obj._deserialize(item)
                self._CustomDomains.append(obj)
        if params.get("Deployment") is not None:
            self._Deployment = ProjectDeployment()
            self._Deployment._deserialize(params.get("Deployment"))
        self._IsAgent = params.get("IsAgent")
        self._AgentFramework = params.get("AgentFramework")
        self._IsTld = params.get("IsTld")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._BuildMachine = params.get("BuildMachine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectDatabase(AbstractModel):
    r"""Databases bound to the project

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>Binding record ID, starting with pgbind-</p>
        :type BindingId: str
        :param _DatabaseId: <p>Database ID</p>
        :type DatabaseId: str
        :param _Name: <p>Database name</p>
        :type Name: str
        :param _DisplayName: <p>Display name</p>
        :type DisplayName: str
        :param _Status: <p>Database status</p>
        :type Status: str
        :param _StorageOverLimit: <p>Whether the storage is set to read-only due to exceeding the limit</p>
        :type StorageOverLimit: bool
        :param _Alias: <p>Environment variable prefix</p>
        :type Alias: str
        :param _DataApiUrl: <p>Data API address. It is not returned if it does not exist.</p>
        :type DataApiUrl: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._Name = None
        self._DisplayName = None
        self._Status = None
        self._StorageOverLimit = None
        self._Alias = None
        self._DataApiUrl = None

    @property
    def BindingId(self):
        r"""<p>Binding record ID, starting with pgbind-</p>
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Name(self):
        r"""<p>Database name</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>Display name</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Status(self):
        r"""<p>Database status</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StorageOverLimit(self):
        r"""<p>Whether the storage is set to read-only due to exceeding the limit</p>
        :rtype: bool
        """
        return self._StorageOverLimit

    @StorageOverLimit.setter
    def StorageOverLimit(self, StorageOverLimit):
        self._StorageOverLimit = StorageOverLimit

    @property
    def Alias(self):
        r"""<p>Environment variable prefix</p>
        :rtype: str
        """
        return self._Alias

    @Alias.setter
    def Alias(self, Alias):
        self._Alias = Alias

    @property
    def DataApiUrl(self):
        r"""<p>Data API address. It is not returned if it does not exist.</p>
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Status = params.get("Status")
        self._StorageOverLimit = params.get("StorageOverLimit")
        self._Alias = params.get("Alias")
        self._DataApiUrl = params.get("DataApiUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectDeployment(AbstractModel):
    r"""Latest deployment of the project.

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>Deployment ID.</p>
        :type DeploymentId: str
        :param _ProjectId: <p>Project ID.</p>
        :type ProjectId: str
        :param _Status: <p>Deployment status.</p>
        :type Status: str
        :param _BuildCost: <p>Build duration, in milliseconds.</p>
        :type BuildCost: str
        :param _ViaMeta: <p>Trigger source.</p>
        :type ViaMeta: str
        :param _Env: <p>Environment slug.</p>
        :type Env: str
        :param _RepoBranch: <p>Branch.</p>
        :type RepoBranch: str
        :param _RepoCommitHash: <p>Commit hash.</p>
        :type RepoCommitHash: str
        :param _RepoCommitMsg: <p>Commit message.</p>
        :type RepoCommitMsg: str
        :param _PreviewUrl: <p>Preview URL.</p>
        :type PreviewUrl: str
        :param _CoverUrl: <p>Cover URL.</p>
        :type CoverUrl: str
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        :param _ModifiedOn: <p>Update time.</p>
        :type ModifiedOn: str
        :param _DplRepoUrl: <p>Repository URL used for this deployment.</p>
        :type DplRepoUrl: str
        """
        self._DeploymentId = None
        self._ProjectId = None
        self._Status = None
        self._BuildCost = None
        self._ViaMeta = None
        self._Env = None
        self._RepoBranch = None
        self._RepoCommitHash = None
        self._RepoCommitMsg = None
        self._PreviewUrl = None
        self._CoverUrl = None
        self._CreatedOn = None
        self._ModifiedOn = None
        self._DplRepoUrl = None

    @property
    def DeploymentId(self):
        r"""<p>Deployment ID.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def Status(self):
        r"""<p>Deployment status.</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BuildCost(self):
        r"""<p>Build duration, in milliseconds.</p>
        :rtype: str
        """
        return self._BuildCost

    @BuildCost.setter
    def BuildCost(self, BuildCost):
        self._BuildCost = BuildCost

    @property
    def ViaMeta(self):
        r"""<p>Trigger source.</p>
        :rtype: str
        """
        return self._ViaMeta

    @ViaMeta.setter
    def ViaMeta(self, ViaMeta):
        self._ViaMeta = ViaMeta

    @property
    def Env(self):
        r"""<p>Environment slug.</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def RepoBranch(self):
        r"""<p>Branch.</p>
        :rtype: str
        """
        return self._RepoBranch

    @RepoBranch.setter
    def RepoBranch(self, RepoBranch):
        self._RepoBranch = RepoBranch

    @property
    def RepoCommitHash(self):
        r"""<p>Commit hash.</p>
        :rtype: str
        """
        return self._RepoCommitHash

    @RepoCommitHash.setter
    def RepoCommitHash(self, RepoCommitHash):
        self._RepoCommitHash = RepoCommitHash

    @property
    def RepoCommitMsg(self):
        r"""<p>Commit message.</p>
        :rtype: str
        """
        return self._RepoCommitMsg

    @RepoCommitMsg.setter
    def RepoCommitMsg(self, RepoCommitMsg):
        self._RepoCommitMsg = RepoCommitMsg

    @property
    def PreviewUrl(self):
        r"""<p>Preview URL.</p>
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl

    @property
    def CoverUrl(self):
        r"""<p>Cover URL.</p>
        :rtype: str
        """
        return self._CoverUrl

    @CoverUrl.setter
    def CoverUrl(self, CoverUrl):
        self._CoverUrl = CoverUrl

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn

    @property
    def ModifiedOn(self):
        r"""<p>Update time.</p>
        :rtype: str
        """
        return self._ModifiedOn

    @ModifiedOn.setter
    def ModifiedOn(self, ModifiedOn):
        self._ModifiedOn = ModifiedOn

    @property
    def DplRepoUrl(self):
        r"""<p>Repository URL used for this deployment.</p>
        :rtype: str
        """
        return self._DplRepoUrl

    @DplRepoUrl.setter
    def DplRepoUrl(self, DplRepoUrl):
        self._DplRepoUrl = DplRepoUrl


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._ProjectId = params.get("ProjectId")
        self._Status = params.get("Status")
        self._BuildCost = params.get("BuildCost")
        self._ViaMeta = params.get("ViaMeta")
        self._Env = params.get("Env")
        self._RepoBranch = params.get("RepoBranch")
        self._RepoCommitHash = params.get("RepoCommitHash")
        self._RepoCommitMsg = params.get("RepoCommitMsg")
        self._PreviewUrl = params.get("PreviewUrl")
        self._CoverUrl = params.get("CoverUrl")
        self._CreatedOn = params.get("CreatedOn")
        self._ModifiedOn = params.get("ModifiedOn")
        self._DplRepoUrl = params.get("DplRepoUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectEnvVar(AbstractModel):
    r"""Environment variables returned in the project list, containing only keys and values.

    """

    def __init__(self):
        r"""
        :param _Key: <p>Variable name</p>
        :type Key: str
        :param _Value: <p>Variable value</p>
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>Variable name</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Variable value</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProjectFilter(AbstractModel):
    r"""Filter conditions for the project list. Values within the same condition are ORed.

    """

    def __init__(self):
        r"""
        :param _Name: <p>Filter field. Valid values: ProjectId, Name, Status, and Provider.</p>
        :type Name: str
        :param _Values: <p>Filter value</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>Filter field. Valid values: ProjectId, Name, Status, and Provider.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>Filter value</p>
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutKVRecordRequest(AbstractModel):
    r"""PutKVRecord request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _Key: <p>UTF-8 text, 1–512 bytes. Spaces are retained. C0/C1 control characters (including DEL) and unpaired UTF-16 surrogates are not allowed.</p>
        :type Key: str
        :param _Value: <p>Non-empty UTF-8 text, 1–1048576 bytes (1 MiB). Unpaired UTF-16 surrogates are not allowed. Submit the text directly without Base64 encoding.</p>
        :type Value: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._Key = None
        self._Value = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>ID of the KV namespace under the site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def Key(self):
        r"""<p>UTF-8 text, 1–512 bytes. Spaces are retained. C0/C1 control characters (including DEL) and unpaired UTF-16 surrogates are not allowed.</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Non-empty UTF-8 text, 1–1048576 bytes (1 MiB). Unpaired UTF-16 surrogates are not allowed. Submit the text directly without Base64 encoding.</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PutKVRecordResponse(AbstractModel):
    r"""PutKVRecord response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class Regions(AbstractModel):
    r"""Project deployment region

    """

    def __init__(self):
        r"""
        :param _Mainland: <p>Chinese mainland region</p>
        :type Mainland: list of str
        :param _Overseas: <p>Overseas region</p>
        :type Overseas: list of str
        """
        self._Mainland = None
        self._Overseas = None

    @property
    def Mainland(self):
        r"""<p>Chinese mainland region</p>
        :rtype: list of str
        """
        return self._Mainland

    @Mainland.setter
    def Mainland(self, Mainland):
        self._Mainland = Mainland

    @property
    def Overseas(self):
        r"""<p>Overseas region</p>
        :rtype: list of str
        """
        return self._Overseas

    @Overseas.setter
    def Overseas(self, Overseas):
        self._Overseas = Overseas


    def _deserialize(self, params):
        self._Mainland = params.get("Mainland")
        self._Overseas = params.get("Overseas")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevealDatabaseCredentialRequest(AbstractModel):
    r"""RevealDatabaseCredential request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p><p>Database ID. The database must be READY.</p>
        :type DatabaseId: str
        :param _Scope: <p>Credential scope. Only `authenticator` is accepted. Default value: `authenticator`.</p><p>Only `authenticator` is accepted. If not passed, the default value `authenticator` is used.</p>
        :type Scope: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._Scope = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p><p>Database ID. The database must be READY.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>Credential scope. Only `authenticator` is accepted. Default value: `authenticator`.</p><p>Only `authenticator` is accepted. If not passed, the default value `authenticator` is used.</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevealDatabaseCredentialResponse(AbstractModel):
    r"""RevealDatabaseCredential response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :type DatabaseId: str
        :param _Scope: <p>Fixed value: authenticator.</p><p>Fixed value: authenticator</p>
        :type Scope: str
        :param _PublishableKey: <p>Public key of Data API, starting with pk_. This field is not returned if it does not exist.</p><p>Starts with pk_. This field is not returned if it does not exist in the ledger.</p>
        :type PublishableKey: str
        :param _SecretKey: <p>Used only on the server side, starting with sk_. This field is not returned if it does not exist.</p><p>Starts with sk_. It can only be stored on the server side. This field is not returned if it does not exist in the ledger.</p>
        :type SecretKey: str
        :param _DataApiHost: <p>Hostname of Data API. This field is not returned if it is unavailable.</p><p>Hostname of Data API</p>
        :type DataApiHost: str
        :param _DataApiUrl: <p>Data API URL. This field is not returned if it is unavailable.</p><p>https://{DataApiHost}/rest/v1</p>
        :type DataApiUrl: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._Scope = None
        self._PublishableKey = None
        self._SecretKey = None
        self._DataApiHost = None
        self._DataApiUrl = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def Scope(self):
        r"""<p>Fixed value: authenticator.</p><p>Fixed value: authenticator</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def PublishableKey(self):
        r"""<p>Public key of Data API, starting with pk_. This field is not returned if it does not exist.</p><p>Starts with pk_. This field is not returned if it does not exist in the ledger.</p>
        :rtype: str
        """
        return self._PublishableKey

    @PublishableKey.setter
    def PublishableKey(self, PublishableKey):
        self._PublishableKey = PublishableKey

    @property
    def SecretKey(self):
        r"""<p>Used only on the server side, starting with sk_. This field is not returned if it does not exist.</p><p>Starts with sk_. It can only be stored on the server side. This field is not returned if it does not exist in the ledger.</p>
        :rtype: str
        """
        return self._SecretKey

    @SecretKey.setter
    def SecretKey(self, SecretKey):
        self._SecretKey = SecretKey

    @property
    def DataApiHost(self):
        r"""<p>Hostname of Data API. This field is not returned if it is unavailable.</p><p>Hostname of Data API</p>
        :rtype: str
        """
        return self._DataApiHost

    @DataApiHost.setter
    def DataApiHost(self, DataApiHost):
        self._DataApiHost = DataApiHost

    @property
    def DataApiUrl(self):
        r"""<p>Data API URL. This field is not returned if it is unavailable.</p><p>https://{DataApiHost}/rest/v1</p>
        :rtype: str
        """
        return self._DataApiUrl

    @DataApiUrl.setter
    def DataApiUrl(self, DataApiUrl):
        self._DataApiUrl = DataApiUrl

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._Scope = params.get("Scope")
        self._PublishableKey = params.get("PublishableKey")
        self._SecretKey = params.get("SecretKey")
        self._DataApiHost = params.get("DataApiHost")
        self._DataApiUrl = params.get("DataApiUrl")
        self._RequestId = params.get("RequestId")


class RevertDeploymentRequest(AbstractModel):
    r"""RevertDeployment request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Makers site ID</p>
        :type ZoneId: str
        :param _ProjectId: <p>Project ID</p>
        :type ProjectId: str
        :param _DeploymentId: <p>Target deployment ID. The deployment must have the Env set to Production and the Status set to Success.</p>
        :type DeploymentId: str
        """
        self._ZoneId = None
        self._ProjectId = None
        self._DeploymentId = None

    @property
    def ZoneId(self):
        r"""<p>Makers site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def ProjectId(self):
        r"""<p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def DeploymentId(self):
        r"""<p>Target deployment ID. The deployment must have the Env set to Production and the Status set to Success.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._ProjectId = params.get("ProjectId")
        self._DeploymentId = params.get("DeploymentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RevertDeploymentResponse(AbstractModel):
    r"""RevertDeployment response structure.

    """

    def __init__(self):
        r"""
        :param _DeploymentId: <p>ID of the production deployment after the switch.</p>
        :type DeploymentId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DeploymentId = None
        self._RequestId = None

    @property
    def DeploymentId(self):
        r"""<p>ID of the production deployment after the switch.</p>
        :rtype: str
        """
        return self._DeploymentId

    @DeploymentId.setter
    def DeploymentId(self, DeploymentId):
        self._DeploymentId = DeploymentId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeploymentId = params.get("DeploymentId")
        self._RequestId = params.get("RequestId")


class RotateDatabaseCredentialRequest(AbstractModel):
    r"""RotateDatabaseCredential request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID. It must belong to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p>
        :type DatabaseId: str
        :param _CredentialType: <p>PUBLISHABLE_KEY: rotates only the PublishableKey. SECRET_KEY: rotates only the SecretKey. ALL: rotates both keys. No default value.</p>
        :type CredentialType: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._CredentialType = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID. It must belong to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database. The database must be in the READY state.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def CredentialType(self):
        r"""<p>PUBLISHABLE_KEY: rotates only the PublishableKey. SECRET_KEY: rotates only the SecretKey. ALL: rotates both keys. No default value.</p>
        :rtype: str
        """
        return self._CredentialType

    @CredentialType.setter
    def CredentialType(self, CredentialType):
        self._CredentialType = CredentialType


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._CredentialType = params.get("CredentialType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RotateDatabaseCredentialResponse(AbstractModel):
    r"""RotateDatabaseCredential response structure.

    """

    def __init__(self):
        r"""
        :param _DatabaseId: <p>ID of the database whose credential has been rotated.</p>
        :type DatabaseId: str
        :param _CredentialType: <p>Scope of this rotation, consistent with the requested value.</p>
        :type CredentialType: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DatabaseId = None
        self._CredentialType = None
        self._RequestId = None

    @property
    def DatabaseId(self):
        r"""<p>ID of the database whose credential has been rotated.</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def CredentialType(self):
        r"""<p>Scope of this rotation, consistent with the requested value.</p>
        :rtype: str
        """
        return self._CredentialType

    @CredentialType.setter
    def CredentialType(self, CredentialType):
        self._CredentialType = CredentialType

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DatabaseId = params.get("DatabaseId")
        self._CredentialType = params.get("CredentialType")
        self._RequestId = params.get("RequestId")


class SwitchConfig(AbstractModel):
    r"""Switch configuration

    """

    def __init__(self):
        r"""
        :param _Switch: on or off
        :type Switch: str
        """
        self._Switch = None

    @property
    def Switch(self):
        r"""on or off
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TenantTokenData(AbstractModel):
    r"""Sub API Token.

    """

    def __init__(self):
        r"""
        :param _TokenId: <p>Token ID</p>
        :type TokenId: str
        :param _Token: <p>Token in plaintext. The CLI in the sandbox uses it to call the Token gateway.</p>
        :type Token: str
        :param _Name: <p>Token name.</p>
        :type Name: str
        :param _Type: <p>Token type. It is always tenant.</p>
        :type Type: str
        :param _Active: <p>Last active time, in Unix seconds. Empty if never used.</p>
        :type Active: int
        :param _Expired: <p>Expiration time, in Unix seconds.</p>
        :type Expired: int
        :param _CreatedOn: <p>Creation time.</p>
        :type CreatedOn: str
        """
        self._TokenId = None
        self._Token = None
        self._Name = None
        self._Type = None
        self._Active = None
        self._Expired = None
        self._CreatedOn = None

    @property
    def TokenId(self):
        r"""<p>Token ID</p>
        :rtype: str
        """
        return self._TokenId

    @TokenId.setter
    def TokenId(self, TokenId):
        self._TokenId = TokenId

    @property
    def Token(self):
        r"""<p>Token in plaintext. The CLI in the sandbox uses it to call the Token gateway.</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def Name(self):
        r"""<p>Token name.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>Token type. It is always tenant.</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Active(self):
        r"""<p>Last active time, in Unix seconds. Empty if never used.</p>
        :rtype: int
        """
        return self._Active

    @Active.setter
    def Active(self, Active):
        self._Active = Active

    @property
    def Expired(self):
        r"""<p>Expiration time, in Unix seconds.</p>
        :rtype: int
        """
        return self._Expired

    @Expired.setter
    def Expired(self, Expired):
        self._Expired = Expired

    @property
    def CreatedOn(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreatedOn

    @CreatedOn.setter
    def CreatedOn(self, CreatedOn):
        self._CreatedOn = CreatedOn


    def _deserialize(self, params):
        self._TokenId = params.get("TokenId")
        self._Token = params.get("Token")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Active = params.get("Active")
        self._Expired = params.get("Expired")
        self._CreatedOn = params.get("CreatedOn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TimingDetail(AbstractModel):
    r"""Time series data point.

    """

    def __init__(self):
        r"""
        :param _Timestamp: <p>Unix timestamp in seconds.</p>
        :type Timestamp: int
        :param _Value: <p>Metric value at the time point.</p>
        :type Value: float
        """
        self._Timestamp = None
        self._Value = None

    @property
    def Timestamp(self):
        r"""<p>Unix timestamp in seconds.</p>
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def Value(self):
        r"""<p>Metric value at the time point.</p>
        :rtype: float
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Timestamp = params.get("Timestamp")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindDatabaseRequest(AbstractModel):
    r"""UnbindDatabase request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :type ZoneId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._DatabaseId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Workspace ID, which must belong to the current account.</p><p>Makers site ID. The site guard is used to confirm that the site belongs to the current account.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindDatabaseResponse(AbstractModel):
    r"""UnbindDatabase response structure.

    """

    def __init__(self):
        r"""
        :param _BindingId: <p>Binding record ID, starting with pgbind-.</p><p>Binding record ID</p>
        :type BindingId: str
        :param _DatabaseId: <p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :type DatabaseId: str
        :param _ProjectId: <p>Project ID.</p><p>Project ID</p>
        :type ProjectId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._BindingId = None
        self._DatabaseId = None
        self._ProjectId = None
        self._RequestId = None

    @property
    def BindingId(self):
        r"""<p>Binding record ID, starting with pgbind-.</p><p>Binding record ID</p>
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def DatabaseId(self):
        r"""<p>ID of the platform-managed PostgreSQL database.</p><p>Database ID</p>
        :rtype: str
        """
        return self._DatabaseId

    @DatabaseId.setter
    def DatabaseId(self, DatabaseId):
        self._DatabaseId = DatabaseId

    @property
    def ProjectId(self):
        r"""<p>Project ID.</p><p>Project ID</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._BindingId = params.get("BindingId")
        self._DatabaseId = params.get("DatabaseId")
        self._ProjectId = params.get("ProjectId")
        self._RequestId = params.get("RequestId")


class UnbindKVNamespaceFromProjectRequest(AbstractModel):
    r"""UnbindKVNamespaceFromProject request structure.

    """

    def __init__(self):
        r"""
        :param _ZoneId: <p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :type ZoneId: str
        :param _NamespaceId: <p>ID of the KV namespace under this site. It must contain at least one non-whitespace character.</p>
        :type NamespaceId: str
        :param _ProjectId: <p>ID of the project under the same site. It must contain at least one non-whitespace character.</p>
        :type ProjectId: str
        """
        self._ZoneId = None
        self._NamespaceId = None
        self._ProjectId = None

    @property
    def ZoneId(self):
        r"""<p>Site ID. It must be explicitly specified and contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def NamespaceId(self):
        r"""<p>ID of the KV namespace under this site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._NamespaceId

    @NamespaceId.setter
    def NamespaceId(self, NamespaceId):
        self._NamespaceId = NamespaceId

    @property
    def ProjectId(self):
        r"""<p>ID of the project under the same site. It must contain at least one non-whitespace character.</p>
        :rtype: str
        """
        return self._ProjectId

    @ProjectId.setter
    def ProjectId(self, ProjectId):
        self._ProjectId = ProjectId


    def _deserialize(self, params):
        self._ZoneId = params.get("ZoneId")
        self._NamespaceId = params.get("NamespaceId")
        self._ProjectId = params.get("ProjectId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindKVNamespaceFromProjectResponse(AbstractModel):
    r"""UnbindKVNamespaceFromProject response structure.

    """

    def __init__(self):
        r"""
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class ZoneDomain(AbstractModel):
    r"""Custom domain names under the site

    """

    def __init__(self):
        r"""
        :param _Type: <p>Custom or Preset</p>
        :type Type: str
        :param _Domain: <p>Domain name</p>
        :type Domain: str
        :param _Status: <p>Domain name status</p>
        :type Status: str
        :param _Env: <p>Bound environment slug. Default value: Production</p>
        :type Env: str
        :param _ZoneId: <p>Site ID</p>
        :type ZoneId: str
        :param _Area: <p>Acceleration region</p>
        :type Area: str
        :param _Cname: <p>CNAME</p>
        :type Cname: str
        :param _MainDomain: <p>Main domain name</p>
        :type MainDomain: str
        :param _Ipv6: <p>IPv6</p>
        :type Ipv6: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _Http2: <p>HTTP/2</p>
        :type Http2: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _OcspStapling: <p>OCSP</p>
        :type OcspStapling: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        :param _ForceRedirect: <p>Force HTTPS</p>
        :type ForceRedirect: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        :param _Hsts: <p>HSTS</p>
        :type Hsts: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        :param _OwnershipVerification: <p>Ownership verification</p>
        :type OwnershipVerification: :class:`tencentcloud.makers.v20261113.models.OwnershipVerification`
        """
        self._Type = None
        self._Domain = None
        self._Status = None
        self._Env = None
        self._ZoneId = None
        self._Area = None
        self._Cname = None
        self._MainDomain = None
        self._Ipv6 = None
        self._Http2 = None
        self._OcspStapling = None
        self._ForceRedirect = None
        self._Hsts = None
        self._OwnershipVerification = None

    @property
    def Type(self):
        r"""<p>Custom or Preset</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Domain(self):
        r"""<p>Domain name</p>
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Status(self):
        r"""<p>Domain name status</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Env(self):
        r"""<p>Bound environment slug. Default value: Production</p>
        :rtype: str
        """
        return self._Env

    @Env.setter
    def Env(self, Env):
        self._Env = Env

    @property
    def ZoneId(self):
        r"""<p>Site ID</p>
        :rtype: str
        """
        return self._ZoneId

    @ZoneId.setter
    def ZoneId(self, ZoneId):
        self._ZoneId = ZoneId

    @property
    def Area(self):
        r"""<p>Acceleration region</p>
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def Cname(self):
        r"""<p>CNAME</p>
        :rtype: str
        """
        return self._Cname

    @Cname.setter
    def Cname(self, Cname):
        self._Cname = Cname

    @property
    def MainDomain(self):
        r"""<p>Main domain name</p>
        :rtype: str
        """
        return self._MainDomain

    @MainDomain.setter
    def MainDomain(self, MainDomain):
        self._MainDomain = MainDomain

    @property
    def Ipv6(self):
        r"""<p>IPv6</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Ipv6

    @Ipv6.setter
    def Ipv6(self, Ipv6):
        self._Ipv6 = Ipv6

    @property
    def Http2(self):
        r"""<p>HTTP/2</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._Http2

    @Http2.setter
    def Http2(self, Http2):
        self._Http2 = Http2

    @property
    def OcspStapling(self):
        r"""<p>OCSP</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.SwitchConfig`
        """
        return self._OcspStapling

    @OcspStapling.setter
    def OcspStapling(self, OcspStapling):
        self._OcspStapling = OcspStapling

    @property
    def ForceRedirect(self):
        r"""<p>Force HTTPS</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.ForceRedirectConfig`
        """
        return self._ForceRedirect

    @ForceRedirect.setter
    def ForceRedirect(self, ForceRedirect):
        self._ForceRedirect = ForceRedirect

    @property
    def Hsts(self):
        r"""<p>HSTS</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.HstsConfig`
        """
        return self._Hsts

    @Hsts.setter
    def Hsts(self, Hsts):
        self._Hsts = Hsts

    @property
    def OwnershipVerification(self):
        r"""<p>Ownership verification</p>
        :rtype: :class:`tencentcloud.makers.v20261113.models.OwnershipVerification`
        """
        return self._OwnershipVerification

    @OwnershipVerification.setter
    def OwnershipVerification(self, OwnershipVerification):
        self._OwnershipVerification = OwnershipVerification


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Domain = params.get("Domain")
        self._Status = params.get("Status")
        self._Env = params.get("Env")
        self._ZoneId = params.get("ZoneId")
        self._Area = params.get("Area")
        self._Cname = params.get("Cname")
        self._MainDomain = params.get("MainDomain")
        if params.get("Ipv6") is not None:
            self._Ipv6 = SwitchConfig()
            self._Ipv6._deserialize(params.get("Ipv6"))
        if params.get("Http2") is not None:
            self._Http2 = SwitchConfig()
            self._Http2._deserialize(params.get("Http2"))
        if params.get("OcspStapling") is not None:
            self._OcspStapling = SwitchConfig()
            self._OcspStapling._deserialize(params.get("OcspStapling"))
        if params.get("ForceRedirect") is not None:
            self._ForceRedirect = ForceRedirectConfig()
            self._ForceRedirect._deserialize(params.get("ForceRedirect"))
        if params.get("Hsts") is not None:
            self._Hsts = HstsConfig()
            self._Hsts._deserialize(params.get("Hsts"))
        if params.get("OwnershipVerification") is not None:
            self._OwnershipVerification = OwnershipVerification()
            self._OwnershipVerification._deserialize(params.get("OwnershipVerification"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        