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


class AbnormalConnectCondition(AbstractModel):
    r"""Abnormal connection conditions.

    """

    def __init__(self):
        r"""
        :param _SynRatioThreshold: <p>SYN packet ratio threshold (percentage). 0 indicates that the check is disabled. If the SYN packet ratio in a connection exceeds the configured threshold, the connection is considered abnormal.</p><p>Valid range: [0, 100]</p>
        :type SynRatioThreshold: int
        :param _SynCountThreshold: <p>SYN packet ratio threshold (percentage). 0 indicates that the check is disabled. If the SYN packet ratio in a connection exceeds the configured threshold, the connection is considered abnormal.</p><p>Valid range: [0, 65535]</p>
        :type SynCountThreshold: int
        :param _ConnectTimeout: <p>Connection timeout (in seconds). 0 indicates that the check is disabled. If no data is received within the configured timeout period, the connection is considered abnormal.</p><p>Valid range: [0, 65535]</p>
        :type ConnectTimeout: int
        :param _EmptyConnection: <p>Whether to enable empty connection protection. If a large number of empty connections are associated with the same client, they are considered abnormal connections.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :type EmptyConnection: str
        """
        self._SynRatioThreshold = None
        self._SynCountThreshold = None
        self._ConnectTimeout = None
        self._EmptyConnection = None

    @property
    def SynRatioThreshold(self):
        r"""<p>SYN packet ratio threshold (percentage). 0 indicates that the check is disabled. If the SYN packet ratio in a connection exceeds the configured threshold, the connection is considered abnormal.</p><p>Valid range: [0, 100]</p>
        :rtype: int
        """
        return self._SynRatioThreshold

    @SynRatioThreshold.setter
    def SynRatioThreshold(self, SynRatioThreshold):
        self._SynRatioThreshold = SynRatioThreshold

    @property
    def SynCountThreshold(self):
        r"""<p>SYN packet ratio threshold (percentage). 0 indicates that the check is disabled. If the SYN packet ratio in a connection exceeds the configured threshold, the connection is considered abnormal.</p><p>Valid range: [0, 65535]</p>
        :rtype: int
        """
        return self._SynCountThreshold

    @SynCountThreshold.setter
    def SynCountThreshold(self, SynCountThreshold):
        self._SynCountThreshold = SynCountThreshold

    @property
    def ConnectTimeout(self):
        r"""<p>Connection timeout (in seconds). 0 indicates that the check is disabled. If no data is received within the configured timeout period, the connection is considered abnormal.</p><p>Valid range: [0, 65535]</p>
        :rtype: int
        """
        return self._ConnectTimeout

    @ConnectTimeout.setter
    def ConnectTimeout(self, ConnectTimeout):
        self._ConnectTimeout = ConnectTimeout

    @property
    def EmptyConnection(self):
        r"""<p>Whether to enable empty connection protection. If a large number of empty connections are associated with the same client, they are considered abnormal connections.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :rtype: str
        """
        return self._EmptyConnection

    @EmptyConnection.setter
    def EmptyConnection(self, EmptyConnection):
        self._EmptyConnection = EmptyConnection


    def _deserialize(self, params):
        self._SynRatioThreshold = params.get("SynRatioThreshold")
        self._SynCountThreshold = params.get("SynCountThreshold")
        self._ConnectTimeout = params.get("ConnectTimeout")
        self._EmptyConnection = params.get("EmptyConnection")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AbnormalConnectionLimit(AbstractModel):
    r"""Abnormal connection protection configuration.

    """

    def __init__(self):
        r"""
        :param _AbnormalConnectThreshold: <p>Limit on the number of abnormal connections, which limits the number of abnormal connections from a single source IP at the same time. 0 indicates that the limit is disabled. Value range: 0-4294967295.</p><p>Valid range: [0, 4294967295]</p>
        :type AbnormalConnectThreshold: int
        :param _AbnormalConnectCondition: <p>Conditions for determining abnormal connections. If any condition is met, it is counted as one abnormal connection.</p>
        :type AbnormalConnectCondition: :class:`tencentcloud.antiddos.v20250903.models.AbnormalConnectCondition`
        """
        self._AbnormalConnectThreshold = None
        self._AbnormalConnectCondition = None

    @property
    def AbnormalConnectThreshold(self):
        r"""<p>Limit on the number of abnormal connections, which limits the number of abnormal connections from a single source IP at the same time. 0 indicates that the limit is disabled. Value range: 0-4294967295.</p><p>Valid range: [0, 4294967295]</p>
        :rtype: int
        """
        return self._AbnormalConnectThreshold

    @AbnormalConnectThreshold.setter
    def AbnormalConnectThreshold(self, AbnormalConnectThreshold):
        self._AbnormalConnectThreshold = AbnormalConnectThreshold

    @property
    def AbnormalConnectCondition(self):
        r"""<p>Conditions for determining abnormal connections. If any condition is met, it is counted as one abnormal connection.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.AbnormalConnectCondition`
        """
        return self._AbnormalConnectCondition

    @AbnormalConnectCondition.setter
    def AbnormalConnectCondition(self, AbnormalConnectCondition):
        self._AbnormalConnectCondition = AbnormalConnectCondition


    def _deserialize(self, params):
        self._AbnormalConnectThreshold = params.get("AbnormalConnectThreshold")
        if params.get("AbnormalConnectCondition") is not None:
            self._AbnormalConnectCondition = AbnormalConnectCondition()
            self._AbnormalConnectCondition._deserialize(params.get("AbnormalConnectCondition"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ConnectionProtectionConfig(AbstractModel):
    r"""Connection attack protection configuration.

    """

    def __init__(self):
        r"""
        :param _SourceIPNewConnectionLimit: <p>Limit on the number of new connections per second from a source IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :type SourceIPNewConnectionLimit: int
        :param _SourceIPConcurrentConnectionLimit: <p>Limit on the number of concurrent connections from a source IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :type SourceIPConcurrentConnectionLimit: int
        :param _DestinationIPNewConnectionLimit: <p>Limit on the number of new connections per second to a destination IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :type DestinationIPNewConnectionLimit: int
        :param _DestinationIPConcurrentConnectionLimit: <p>Limit on the number of concurrent connections to a destination IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :type DestinationIPConcurrentConnectionLimit: int
        :param _AbnormalConnectionLimit: <p>Limit on abnormal connections from a source IP.</p>
        :type AbnormalConnectionLimit: :class:`tencentcloud.antiddos.v20250903.models.AbnormalConnectionLimit`
        """
        self._SourceIPNewConnectionLimit = None
        self._SourceIPConcurrentConnectionLimit = None
        self._DestinationIPNewConnectionLimit = None
        self._DestinationIPConcurrentConnectionLimit = None
        self._AbnormalConnectionLimit = None

    @property
    def SourceIPNewConnectionLimit(self):
        r"""<p>Limit on the number of new connections per second from a source IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :rtype: int
        """
        return self._SourceIPNewConnectionLimit

    @SourceIPNewConnectionLimit.setter
    def SourceIPNewConnectionLimit(self, SourceIPNewConnectionLimit):
        self._SourceIPNewConnectionLimit = SourceIPNewConnectionLimit

    @property
    def SourceIPConcurrentConnectionLimit(self):
        r"""<p>Limit on the number of concurrent connections from a source IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :rtype: int
        """
        return self._SourceIPConcurrentConnectionLimit

    @SourceIPConcurrentConnectionLimit.setter
    def SourceIPConcurrentConnectionLimit(self, SourceIPConcurrentConnectionLimit):
        self._SourceIPConcurrentConnectionLimit = SourceIPConcurrentConnectionLimit

    @property
    def DestinationIPNewConnectionLimit(self):
        r"""<p>Limit on the number of new connections per second to a destination IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :rtype: int
        """
        return self._DestinationIPNewConnectionLimit

    @DestinationIPNewConnectionLimit.setter
    def DestinationIPNewConnectionLimit(self, DestinationIPNewConnectionLimit):
        self._DestinationIPNewConnectionLimit = DestinationIPNewConnectionLimit

    @property
    def DestinationIPConcurrentConnectionLimit(self):
        r"""<p>Limit on the number of concurrent connections to a destination IP. 0 indicates no limit (disabled), and a value greater than 0 enables the limit. New connections are limited after the threshold is reached.</p><p>Value range: [0, 4294967295]</p>
        :rtype: int
        """
        return self._DestinationIPConcurrentConnectionLimit

    @DestinationIPConcurrentConnectionLimit.setter
    def DestinationIPConcurrentConnectionLimit(self, DestinationIPConcurrentConnectionLimit):
        self._DestinationIPConcurrentConnectionLimit = DestinationIPConcurrentConnectionLimit

    @property
    def AbnormalConnectionLimit(self):
        r"""<p>Limit on abnormal connections from a source IP.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.AbnormalConnectionLimit`
        """
        return self._AbnormalConnectionLimit

    @AbnormalConnectionLimit.setter
    def AbnormalConnectionLimit(self, AbnormalConnectionLimit):
        self._AbnormalConnectionLimit = AbnormalConnectionLimit


    def _deserialize(self, params):
        self._SourceIPNewConnectionLimit = params.get("SourceIPNewConnectionLimit")
        self._SourceIPConcurrentConnectionLimit = params.get("SourceIPConcurrentConnectionLimit")
        self._DestinationIPNewConnectionLimit = params.get("DestinationIPNewConnectionLimit")
        self._DestinationIPConcurrentConnectionLimit = params.get("DestinationIPConcurrentConnectionLimit")
        if params.get("AbnormalConnectionLimit") is not None:
            self._AbnormalConnectionLimit = AbnormalConnectionLimit()
            self._AbnormalConnectionLimit._deserialize(params.get("AbnormalConnectionLimit"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProtectionRequest(AbstractModel):
    r"""CreateProtection request structure.

    """

    def __init__(self):
        r"""
        :param _Name: <p>Protection instance name.</p><p>Input limit: The protection instance name can contain up to 60 characters and must be unique under the same root account.</p>
        :type Name: str
        :param _ProtectionLevel: <p>Protection level of the protection instance.</p><p>Valid values:</p><ul><li>advanced: Advanced protection;</li><li>ultimate: Ultimate protection, available only when the current root account has subscribed to any protection capacity add-on.</li></ul><p>Available protection levels vary by subscription plan, and the types of protected resources and protection capacity that can be connected also vary accordingly. For details, see <a href="https://www.tencentcloud.com/document/product/297/137986?from_cn_redirect=1">DDoS Protection Capacity Description</a>.</p>
        :type ProtectionLevel: str
        :param _Tags: <p>Tag. It is used for permission control and cost allocation of protection instances.<p>You need to first create the corresponding tag in the <a href="https://console.tencentcloud.com/tag/taglist">Tag Console</a> before you can pass in the tag key and tag value here.</p></p>
        :type Tags: list of TagInfo
        """
        self._Name = None
        self._ProtectionLevel = None
        self._Tags = None

    @property
    def Name(self):
        r"""<p>Protection instance name.</p><p>Input limit: The protection instance name can contain up to 60 characters and must be unique under the same root account.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ProtectionLevel(self):
        r"""<p>Protection level of the protection instance.</p><p>Valid values:</p><ul><li>advanced: Advanced protection;</li><li>ultimate: Ultimate protection, available only when the current root account has subscribed to any protection capacity add-on.</li></ul><p>Available protection levels vary by subscription plan, and the types of protected resources and protection capacity that can be connected also vary accordingly. For details, see <a href="https://www.tencentcloud.com/document/product/297/137986?from_cn_redirect=1">DDoS Protection Capacity Description</a>.</p>
        :rtype: str
        """
        return self._ProtectionLevel

    @ProtectionLevel.setter
    def ProtectionLevel(self, ProtectionLevel):
        self._ProtectionLevel = ProtectionLevel

    @property
    def Tags(self):
        r"""<p>Tag. It is used for permission control and cost allocation of protection instances.<p>You need to first create the corresponding tag in the <a href="https://console.tencentcloud.com/tag/taglist">Tag Console</a> before you can pass in the tag key and tag value here.</p></p>
        :rtype: list of TagInfo
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._ProtectionLevel = params.get("ProtectionLevel")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = TagInfo()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateProtectionResponse(AbstractModel):
    r"""CreateProtection response structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>Protection instance ID.</p>
        :type ProtectionId: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ProtectionId = None
        self._RequestId = None

    @property
    def ProtectionId(self):
        r"""<p>Protection instance ID.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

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
        self._ProtectionId = params.get("ProtectionId")
        self._RequestId = params.get("RequestId")


class DDoSBlockRecord(AbstractModel):
    r"""Block history

    """

    def __init__(self):
        r"""
        :param _Resource: <p>Blocked resources, public IP address, for example:</p><ul><li>Public IP address: 117.175.94.231.</li></ul>
        :type Resource: str
        :param _BlockTime: <p>The time when it was blocked.</p>
        :type BlockTime: str
        :param _Status: <p>Blocking and unblocking status.</p><p>Enumeration value:</p><ul><li>Blocked: Blocked;</li><li>Unblocking: Unblocking;</li><li>Unblocked: Unblocked.</li></ul>
        :type Status: str
        """
        self._Resource = None
        self._BlockTime = None
        self._Status = None

    @property
    def Resource(self):
        r"""<p>Blocked resources, public IP address, for example:</p><ul><li>Public IP address: 117.175.94.231.</li></ul>
        :rtype: str
        """
        return self._Resource

    @Resource.setter
    def Resource(self, Resource):
        self._Resource = Resource

    @property
    def BlockTime(self):
        r"""<p>The time when it was blocked.</p>
        :rtype: str
        """
        return self._BlockTime

    @BlockTime.setter
    def BlockTime(self, BlockTime):
        self._BlockTime = BlockTime

    @property
    def Status(self):
        r"""<p>Blocking and unblocking status.</p><p>Enumeration value:</p><ul><li>Blocked: Blocked;</li><li>Unblocking: Unblocking;</li><li>Unblocked: Unblocked.</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._Resource = params.get("Resource")
        self._BlockTime = params.get("BlockTime")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DDoSUnblockQuota(AbstractModel):
    r"""Unconsumed unblocking quota info of the current account. Users who purchase Anti-DDoS products have a default unblocking quota of 3 resources. The system will reset the unblocking quota count at zero point (UTC+8) time zone each day. Unused unblocking quota on the day will not accumulate to the next day. The unblocking quota for Anti-DDoS Package (Lite) is 3 resources per month and resets monthly.

    """

    def __init__(self):
        r"""
        :param _TotalQuota: <p>Total quota of the number of unblocking times.</p>
        :type TotalQuota: int
        :param _UsedQuota: <p>Total quota used.</p>
        :type UsedQuota: int
        :param _QuotaStartTime: <p>Start time when the quota takes effect.</p>
        :type QuotaStartTime: str
        :param _QuotaEndTime: <p>End time when the quota takes effect.</p>
        :type QuotaEndTime: str
        """
        self._TotalQuota = None
        self._UsedQuota = None
        self._QuotaStartTime = None
        self._QuotaEndTime = None

    @property
    def TotalQuota(self):
        r"""<p>Total quota of the number of unblocking times.</p>
        :rtype: int
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def UsedQuota(self):
        r"""<p>Total quota used.</p>
        :rtype: int
        """
        return self._UsedQuota

    @UsedQuota.setter
    def UsedQuota(self, UsedQuota):
        self._UsedQuota = UsedQuota

    @property
    def QuotaStartTime(self):
        r"""<p>Start time when the quota takes effect.</p>
        :rtype: str
        """
        return self._QuotaStartTime

    @QuotaStartTime.setter
    def QuotaStartTime(self, QuotaStartTime):
        self._QuotaStartTime = QuotaStartTime

    @property
    def QuotaEndTime(self):
        r"""<p>End time when the quota takes effect.</p>
        :rtype: str
        """
        return self._QuotaEndTime

    @QuotaEndTime.setter
    def QuotaEndTime(self, QuotaEndTime):
        self._QuotaEndTime = QuotaEndTime


    def _deserialize(self, params):
        self._TotalQuota = params.get("TotalQuota")
        self._UsedQuota = params.get("UsedQuota")
        self._QuotaStartTime = params.get("QuotaStartTime")
        self._QuotaEndTime = params.get("QuotaEndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DefaultProtectionConfig(AbstractModel):
    r"""DDoS default protection configuration, which is used to set the sensitivity level of the cleansing policy.

    """

    def __init__(self):
        r"""
        :param _SensitivityLevel: <p>DDoS protection sensitivity level configuration, which determines the sensitivity of the cleansing policy.</p><p>Valid values:</p><ul><li>high: High sensitivity. The cleansing policy is relatively strict. It is recommended when attack traffic passes through in normal mode.</li><li>medium: Medium sensitivity (default). The cleansing policy is suitable for most services and can effectively protect against common attacks.</li><li>low: Low sensitivity. The cleansing policy is relatively loose and only protects against attack packets with clear attack characteristics.</li></ul><p>For details, see <a href="https://www.tencentcloud.com/document/product/297/139103?from_cn_redirect=1">Protection Policies for Each Protection Sensitivity Level</a>.</p>
        :type SensitivityLevel: str
        """
        self._SensitivityLevel = None

    @property
    def SensitivityLevel(self):
        r"""<p>DDoS protection sensitivity level configuration, which determines the sensitivity of the cleansing policy.</p><p>Valid values:</p><ul><li>high: High sensitivity. The cleansing policy is relatively strict. It is recommended when attack traffic passes through in normal mode.</li><li>medium: Medium sensitivity (default). The cleansing policy is suitable for most services and can effectively protect against common attacks.</li><li>low: Low sensitivity. The cleansing policy is relatively loose and only protects against attack packets with clear attack characteristics.</li></ul><p>For details, see <a href="https://www.tencentcloud.com/document/product/297/139103?from_cn_redirect=1">Protection Policies for Each Protection Sensitivity Level</a>.</p>
        :rtype: str
        """
        return self._SensitivityLevel

    @SensitivityLevel.setter
    def SensitivityLevel(self, SensitivityLevel):
        self._SensitivityLevel = SensitivityLevel


    def _deserialize(self, params):
        self._SensitivityLevel = params.get("SensitivityLevel")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProtectionRequest(AbstractModel):
    r"""DeleteProtection request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>ID of the protection instance.</p>
        :type ProtectionId: str
        """
        self._ProtectionId = None

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteProtectionResponse(AbstractModel):
    r"""DeleteProtection response structure.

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


class DescribeDDoSBlockRecordsRequest(AbstractModel):
    r"""DescribeDDoSBlockRecords request structure.

    """

    def __init__(self):
        r"""
        :param _StartTime: <p>Start time of the query. Support up to data query for the past one year.</p><p>Parameter format: 2026-02-04T11:30:00+08:00.</p>
        :type StartTime: str
        :param _EndTime: <p>End time of query. The query time range (EndTime - StartTime) must be less than or equal to 31 days.</p><p>Parameter format: 2026-03-04T11:30:00+08:00.</p>
        :type EndTime: str
        :param _Filters: <p>Filter criteria. The maximum number of Filters.Values is 20. If this parameter is left empty, return the current list of resources blocked under the appid. Detailed filter criteria:</p><ul><li> Resource: Filter by blocked IP or six-segment resource format;</li><li> Status: Filter by blocked resource status.</li></ul><p>When Filters.Name value is Status, Filters.Values valid values:</p><ul><li>Blocked: blocked;</li><li>Unblocking: unblocking;</li><li>Unblocked: unblocked.</li></ul>
        :type Filters: list of Filter
        :param _Limit: <p>Paginated query limit count. Maximum value: 100.</p><p>Default value: 20</p>
        :type Limit: int
        :param _Offset: <p>Paginated query offset.</p><p>Default value: 0.</p>
        :type Offset: int
        """
        self._StartTime = None
        self._EndTime = None
        self._Filters = None
        self._Limit = None
        self._Offset = None

    @property
    def StartTime(self):
        r"""<p>Start time of the query. Support up to data query for the past one year.</p><p>Parameter format: 2026-02-04T11:30:00+08:00.</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time of query. The query time range (EndTime - StartTime) must be less than or equal to 31 days.</p><p>Parameter format: 2026-03-04T11:30:00+08:00.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Filters(self):
        r"""<p>Filter criteria. The maximum number of Filters.Values is 20. If this parameter is left empty, return the current list of resources blocked under the appid. Detailed filter criteria:</p><ul><li> Resource: Filter by blocked IP or six-segment resource format;</li><li> Status: Filter by blocked resource status.</li></ul><p>When Filters.Name value is Status, Filters.Values valid values:</p><ul><li>Blocked: blocked;</li><li>Unblocking: unblocking;</li><li>Unblocked: unblocked.</li></ul>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Limit(self):
        r"""<p>Paginated query limit count. Maximum value: 100.</p><p>Default value: 20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Offset(self):
        r"""<p>Paginated query offset.</p><p>Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Limit = params.get("Limit")
        self._Offset = params.get("Offset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDDoSBlockRecordsResponse(AbstractModel):
    r"""DescribeDDoSBlockRecords response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of block and unblock records.</p>
        :type TotalCount: int
        :param _BlockRecords: <p>Unblock record.</p>
        :type BlockRecords: list of DDoSBlockRecord
        :param _UnblockQuotaInfo: <p>Quota information of the number of unblocking times.</p>
        :type UnblockQuotaInfo: :class:`tencentcloud.antiddos.v20250903.models.DDoSUnblockQuota`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._BlockRecords = None
        self._UnblockQuotaInfo = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of block and unblock records.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def BlockRecords(self):
        r"""<p>Unblock record.</p>
        :rtype: list of DDoSBlockRecord
        """
        return self._BlockRecords

    @BlockRecords.setter
    def BlockRecords(self, BlockRecords):
        self._BlockRecords = BlockRecords

    @property
    def UnblockQuotaInfo(self):
        r"""<p>Quota information of the number of unblocking times.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DDoSUnblockQuota`
        """
        return self._UnblockQuotaInfo

    @UnblockQuotaInfo.setter
    def UnblockQuotaInfo(self, UnblockQuotaInfo):
        self._UnblockQuotaInfo = UnblockQuotaInfo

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
        if params.get("BlockRecords") is not None:
            self._BlockRecords = []
            for item in params.get("BlockRecords"):
                obj = DDoSBlockRecord()
                obj._deserialize(item)
                self._BlockRecords.append(obj)
        if params.get("UnblockQuotaInfo") is not None:
            self._UnblockQuotaInfo = DDoSUnblockQuota()
            self._UnblockQuotaInfo._deserialize(params.get("UnblockQuotaInfo"))
        self._RequestId = params.get("RequestId")


class DescribeDDoSProtectionPolicyRequest(AbstractModel):
    r"""DescribeDDoSProtectionPolicy request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>Protection instance ID.</p>
        :type ProtectionId: str
        """
        self._ProtectionId = None

    @property
    def ProtectionId(self):
        r"""<p>Protection instance ID.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDDoSProtectionPolicyResponse(AbstractModel):
    r"""DescribeDDoSProtectionPolicy response structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionPolicy: <p>DDoS protection policy.</p>
        :type ProtectionPolicy: :class:`tencentcloud.antiddos.v20250903.models.ProtectionPolicy`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ProtectionPolicy = None
        self._RequestId = None

    @property
    def ProtectionPolicy(self):
        r"""<p>DDoS protection policy.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ProtectionPolicy`
        """
        return self._ProtectionPolicy

    @ProtectionPolicy.setter
    def ProtectionPolicy(self, ProtectionPolicy):
        self._ProtectionPolicy = ProtectionPolicy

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
        if params.get("ProtectionPolicy") is not None:
            self._ProtectionPolicy = ProtectionPolicy()
            self._ProtectionPolicy._deserialize(params.get("ProtectionPolicy"))
        self._RequestId = params.get("RequestId")


class DescribeProtectionResourcesRequest(AbstractModel):
    r"""DescribeProtectionResources request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>ID of the protection instance.</p>
        :type ProtectionId: str
        :param _Offset: <p>Pagination query offset. Default value: 0.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of results returned by pagination query. Default value: 20. Maximum value: 100.</p>
        :type Limit: int
        :param _Filters: <p>Filter conditions.<p>The maximum number of elements in the <code>Filters</code> array is 20. If this parameter is not specified, all protected resources under the protection instance are returned.</p><p>Supported filter fields:</p><ul><li><code>ResourceType</code>: Filters by protected resource type. Valid values:<ul><li><code>cvm</code>: CVM instance.</li><li><code>lighthouse</code>: Lighthouse instance.</li><li><code>clb</code>: CLB instance.</li><li><code>eip</code>: EIP.</li><li><code>waf</code>: WAF instance.</li><li><code>teo_l7_domain</code>: EdgeOne domain.</li><li><code>teo_l4_proxy</code>: EdgeOne L4 proxy.</li></ul></li></ul></p>
        :type Filters: list of ProtectionFilter
        """
        self._ProtectionId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

    @property
    def Offset(self):
        r"""<p>Pagination query offset. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of results returned by pagination query. Default value: 20. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>Filter conditions.<p>The maximum number of elements in the <code>Filters</code> array is 20. If this parameter is not specified, all protected resources under the protection instance are returned.</p><p>Supported filter fields:</p><ul><li><code>ResourceType</code>: Filters by protected resource type. Valid values:<ul><li><code>cvm</code>: CVM instance.</li><li><code>lighthouse</code>: Lighthouse instance.</li><li><code>clb</code>: CLB instance.</li><li><code>eip</code>: EIP.</li><li><code>waf</code>: WAF instance.</li><li><code>teo_l7_domain</code>: EdgeOne domain.</li><li><code>teo_l4_proxy</code>: EdgeOne L4 proxy.</li></ul></li></ul></p>
        :rtype: list of ProtectionFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = ProtectionFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProtectionResourcesResponse(AbstractModel):
    r"""DescribeProtectionResources response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of protected resources that meet the conditions.</p>
        :type TotalCount: int
        :param _ResourceInfos: <p>List of detailed protected resource information.</p>
        :type ResourceInfos: list of ResourceInfo
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._ResourceInfos = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Total number of protected resources that meet the conditions.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ResourceInfos(self):
        r"""<p>List of detailed protected resource information.</p>
        :rtype: list of ResourceInfo
        """
        return self._ResourceInfos

    @ResourceInfos.setter
    def ResourceInfos(self, ResourceInfos):
        self._ResourceInfos = ResourceInfos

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
        if params.get("ResourceInfos") is not None:
            self._ResourceInfos = []
            for item in params.get("ResourceInfos"):
                obj = ResourceInfo()
                obj._deserialize(item)
                self._ResourceInfos.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeProtectionsRequest(AbstractModel):
    r"""DescribeProtections request structure.

    """

    def __init__(self):
        r"""
        :param _Filters: <p>Filter conditions.<p>The maximum number of elements in the <code>Filters</code> array is 20. If this parameter is not specified, all protection instances that the current account has permission to access are returned.</p><p>Supported filter fields:</p><ul><li><code>Name</code>: Filter by protection instance name.</li><li><code>ProtectionId</code>: Filter by protection instance ID.</li><li><code>ProtectionLevel</code>: Filter by protection instance level. Valid values: <ul><li><code>advanced</code>: Advanced protection.</li><li><code>ultimate</code>: Ultimate protection.</li></ul></li><li><code>Status</code>: Filter by protection instance status. Valid values: <ul><li><code>protecting</code>: Protecting.</li><li><code>processing</code>: Changing.</li><li><code>disabling</code>: Isolating or deleting.</li><li><code>disabled</code>: Isolated.</li></ul></li><li><code>TagKey</code>: Filter by tag key.</li><li><code>TagValue</code>: Filter by tag value.</li></ul><p>Filter field names supported for fuzzy query include <code>Name</code>, <code>ProtectionId</code>, <code>ProtectionLevel</code>, <code>Status</code>, <code>TagKey</code>, and <code>TagValue</code>.</p></p>
        :type Filters: list of ProtectionFilter
        :param _Offset: <p>Pagination query offset. Default value: 0.</p>
        :type Offset: int
        :param _Limit: <p>Maximum number of results per page for pagination query. Default value: 20. Maximum value: 100.</p>
        :type Limit: int
        """
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def Filters(self):
        r"""<p>Filter conditions.<p>The maximum number of elements in the <code>Filters</code> array is 20. If this parameter is not specified, all protection instances that the current account has permission to access are returned.</p><p>Supported filter fields:</p><ul><li><code>Name</code>: Filter by protection instance name.</li><li><code>ProtectionId</code>: Filter by protection instance ID.</li><li><code>ProtectionLevel</code>: Filter by protection instance level. Valid values: <ul><li><code>advanced</code>: Advanced protection.</li><li><code>ultimate</code>: Ultimate protection.</li></ul></li><li><code>Status</code>: Filter by protection instance status. Valid values: <ul><li><code>protecting</code>: Protecting.</li><li><code>processing</code>: Changing.</li><li><code>disabling</code>: Isolating or deleting.</li><li><code>disabled</code>: Isolated.</li></ul></li><li><code>TagKey</code>: Filter by tag key.</li><li><code>TagValue</code>: Filter by tag value.</li></ul><p>Filter field names supported for fuzzy query include <code>Name</code>, <code>ProtectionId</code>, <code>ProtectionLevel</code>, <code>Status</code>, <code>TagKey</code>, and <code>TagValue</code>.</p></p>
        :rtype: list of ProtectionFilter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>Pagination query offset. Default value: 0.</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>Maximum number of results per page for pagination query. Default value: 20. Maximum value: 100.</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = ProtectionFilter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeProtectionsResponse(AbstractModel):
    r"""DescribeProtections response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Number of protection instances that meet the conditions.</p>
        :type TotalCount: int
        :param _Protections: <p>Detailed information list of protection instances.</p>
        :type Protections: list of ProtectionInfo
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Protections = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>Number of protection instances that meet the conditions.</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Protections(self):
        r"""<p>Detailed information list of protection instances.</p>
        :rtype: list of ProtectionInfo
        """
        return self._Protections

    @Protections.setter
    def Protections(self, Protections):
        self._Protections = Protections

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
        if params.get("Protections") is not None:
            self._Protections = []
            for item in params.get("Protections"):
                obj = ProtectionInfo()
                obj._deserialize(item)
                self._Protections.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeResourceProtectionsRequest(AbstractModel):
    r"""DescribeResourceProtections request structure.

    """

    def __init__(self):
        r"""
        :param _Resources: <p>Protected resource, which must be in the six-segment resource format. The specific formats are as follows:<ul><li>CVM: <code>qcs::cvm:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>Lighthouse: <code>qcs::lighthouse:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>CLB: <code>qcs::clb:${region}:uin/${uin}:clb/${LoadBalancerId}</code></li><li>EIP: <code>qcs::cvm:${region}:uin/${uin}:eip/${AddressId}</code></li><li>WAF: <code>qcs::waf:${region}:uin/${uin}:waf/${InstanceId}</code></li><li>EdgeOne domain: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/Domain/${Domain}</code></li><li>EdgeOne L4 proxy: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/L4Proxy/${InstanceId}</code></li></ul></p><p>For valid values, see <a href="https://www.tencentcloud.com/document/product/598/67350?from_cn_redirect=1">CAM-enabled APIs</a></p>
        :type Resources: list of str
        """
        self._Resources = None

    @property
    def Resources(self):
        r"""<p>Protected resource, which must be in the six-segment resource format. The specific formats are as follows:<ul><li>CVM: <code>qcs::cvm:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>Lighthouse: <code>qcs::lighthouse:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>CLB: <code>qcs::clb:${region}:uin/${uin}:clb/${LoadBalancerId}</code></li><li>EIP: <code>qcs::cvm:${region}:uin/${uin}:eip/${AddressId}</code></li><li>WAF: <code>qcs::waf:${region}:uin/${uin}:waf/${InstanceId}</code></li><li>EdgeOne domain: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/Domain/${Domain}</code></li><li>EdgeOne L4 proxy: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/L4Proxy/${InstanceId}</code></li></ul></p><p>For valid values, see <a href="https://www.tencentcloud.com/document/product/598/67350?from_cn_redirect=1">CAM-enabled APIs</a></p>
        :rtype: list of str
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources


    def _deserialize(self, params):
        self._Resources = params.get("Resources")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeResourceProtectionsResponse(AbstractModel):
    r"""DescribeResourceProtections response structure.

    """

    def __init__(self):
        r"""
        :param _ResourceProtections: <p>List of protection instances corresponding to the protected resource. If the resource is not bound to any protection instance, an empty array is returned.</p>
        :type ResourceProtections: list of ResourceProtection
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ResourceProtections = None
        self._RequestId = None

    @property
    def ResourceProtections(self):
        r"""<p>List of protection instances corresponding to the protected resource. If the resource is not bound to any protection instance, an empty array is returned.</p>
        :rtype: list of ResourceProtection
        """
        return self._ResourceProtections

    @ResourceProtections.setter
    def ResourceProtections(self, ResourceProtections):
        self._ResourceProtections = ResourceProtections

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
        if params.get("ResourceProtections") is not None:
            self._ResourceProtections = []
            for item in params.get("ResourceProtections"):
                obj = ResourceProtection()
                obj._deserialize(item)
                self._ResourceProtections.append(obj)
        self._RequestId = params.get("RequestId")


class Filter(AbstractModel):
    r"""Describe key-value pair filter, used for condition filtering query, such as filtering ID, name, status. When multiple Filters exist, the relationship between Filters is logical AND. When the same Filter has multiple Values, the relationship between Values under the same Filter is logical OR.

    """

    def __init__(self):
        r"""
        :param _Name: <p>Fields to be filtered. Check corresponding API for specific available values.</p>
        :type Name: str
        :param _Values: <p>Field's filter value.</p>
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""<p>Fields to be filtered. Check corresponding API for specific available values.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>Field's filter value.</p>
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
        


class GeoBlockingConfig(AbstractModel):
    r"""Region blocking configuration.

    """

    def __init__(self):
        r"""
        :param _GeoCode: <p>List of regions to block. Two-letter codes compliant with the <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2"> ISO 3166-1 alpha-2 </a> standard are used.</p>
        :type GeoCode: list of str
        """
        self._GeoCode = None

    @property
    def GeoCode(self):
        r"""<p>List of regions to block. Two-letter codes compliant with the <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2"> ISO 3166-1 alpha-2 </a> standard are used.</p>
        :rtype: list of str
        """
        return self._GeoCode

    @GeoCode.setter
    def GeoCode(self, GeoCode):
        self._GeoCode = GeoCode


    def _deserialize(self, params):
        self._GeoCode = params.get("GeoCode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IPACLRule(AbstractModel):
    r"""IP allowlist and blocklist rule.

    """

    def __init__(self):
        r"""
        :param _Action: <p>Action.</p><p>Valid values:</p><ul><li>drop: blocklist (block).</li><li>allow: allowlist (allow).</li></ul>
        :type Action: str
        :param _IPs: <p>IP list.</p><p>Format: IPv4, IPv6, and CIDR formats are supported.</p>
        :type IPs: list of str
        """
        self._Action = None
        self._IPs = None

    @property
    def Action(self):
        r"""<p>Action.</p><p>Valid values:</p><ul><li>drop: blocklist (block).</li><li>allow: allowlist (allow).</li></ul>
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def IPs(self):
        r"""<p>IP list.</p><p>Format: IPv4, IPv6, and CIDR formats are supported.</p>
        :rtype: list of str
        """
        return self._IPs

    @IPs.setter
    def IPs(self, IPs):
        self._IPs = IPs


    def _deserialize(self, params):
        self._Action = params.get("Action")
        self._IPs = params.get("IPs")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IPACLRules(AbstractModel):
    r"""List of IP allowlist and blocklist rules.

    """

    def __init__(self):
        r"""
        :param _Rules: <p>List of IP allowlist and blocklist rules.</p>
        :type Rules: list of IPACLRule
        """
        self._Rules = None

    @property
    def Rules(self):
        r"""<p>List of IP allowlist and blocklist rules.</p>
        :rtype: list of IPACLRule
        """
        return self._Rules

    @Rules.setter
    def Rules(self, Rules):
        self._Rules = Rules


    def _deserialize(self, params):
        if params.get("Rules") is not None:
            self._Rules = []
            for item in params.get("Rules"):
                obj = IPACLRule()
                obj._deserialize(item)
                self._Rules.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDDoSProtectionPolicyRequest(AbstractModel):
    r"""ModifyDDoSProtectionPolicy request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>Protected instance ID.</p>
        :type ProtectionId: str
        :param _ProtectionPolicy: <p>Protection policy.</p><p>Partial modification is supported: For each sub-policy under <code>ProtectionPolicy</code>, sub-policies not passed in the input parameters remain unchanged.</p>
        :type ProtectionPolicy: :class:`tencentcloud.antiddos.v20250903.models.ProtectionPolicy`
        """
        self._ProtectionId = None
        self._ProtectionPolicy = None

    @property
    def ProtectionId(self):
        r"""<p>Protected instance ID.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

    @property
    def ProtectionPolicy(self):
        r"""<p>Protection policy.</p><p>Partial modification is supported: For each sub-policy under <code>ProtectionPolicy</code>, sub-policies not passed in the input parameters remain unchanged.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ProtectionPolicy`
        """
        return self._ProtectionPolicy

    @ProtectionPolicy.setter
    def ProtectionPolicy(self, ProtectionPolicy):
        self._ProtectionPolicy = ProtectionPolicy


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        if params.get("ProtectionPolicy") is not None:
            self._ProtectionPolicy = ProtectionPolicy()
            self._ProtectionPolicy._deserialize(params.get("ProtectionPolicy"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyDDoSProtectionPolicyResponse(AbstractModel):
    r"""ModifyDDoSProtectionPolicy response structure.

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


class ModifyProtectionRequest(AbstractModel):
    r"""ModifyProtection request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>ID of the protection instance.</p>
        :type ProtectionId: str
        :param _Name: <p>Name of the protection instance.</p><p>Input limit: The name can contain up to 60 characters and must be unique under the same root account.</p>
        :type Name: str
        """
        self._ProtectionId = None
        self._Name = None

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

    @property
    def Name(self):
        r"""<p>Name of the protection instance.</p><p>Input limit: The name can contain up to 60 characters and must be unique under the same root account.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProtectionResourceRequest(AbstractModel):
    r"""ModifyProtectionResource request structure.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>ID of the protection instance.</p>
        :type ProtectionId: str
        :param _Mode: <p>Operation type.</p><p>Valid values:</p><ul><li>APPEND: Adds new protected resources to the protection instance.</li><li>UPDATE: Replaces all protected resources in the protection instance.</li><li>REMOVE: Removes specified protected resources from the protection instance.</li></ul><p>Default value: APPEND</p>
        :type Mode: str
        :param _Resources: <p>Protected resources, which must be in the six-segment resource format. The specific formats are as follows:<ul><li>CVM: <code>qcs::cvm:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>Lighthouse: <code>qcs::lighthouse:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>CLB: <code>qcs::clb:${region}:uin/${uin}:clb/${LoadBalancerId}</code></li><li>EIP: <code>qcs::cvm:${region}:uin/${uin}:eip/${AddressId}</code></li><li>WAF: <code>qcs::waf:${region}:uin/${uin}:waf/${InstanceId}</code></li><li>EdgeOne domain: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/Domain/${Domain}</code></li><li>EdgeOne L4 proxy: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/L4Proxy/${InstanceId}</code></li></ul></p><p>For valid values, see <a href="https://www.tencentcloud.com/document/product/598/67350?from_cn_redirect=1">CAM-supported APIs</a></p>
        :type Resources: list of str
        :param _ConflictStrategy: <p>Conflict policy.</p><p>Valid values:</p><ul><li>REJECT: Rejects the operation if any protected resource already exists in another protection instance.</li><li>FORCE: Forcibly adds the protected resource to the current instance if it already exists in another protection instance.</li></ul><p>Default value: REJECT</p>
        :type ConflictStrategy: str
        """
        self._ProtectionId = None
        self._Mode = None
        self._Resources = None
        self._ConflictStrategy = None

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

    @property
    def Mode(self):
        r"""<p>Operation type.</p><p>Valid values:</p><ul><li>APPEND: Adds new protected resources to the protection instance.</li><li>UPDATE: Replaces all protected resources in the protection instance.</li><li>REMOVE: Removes specified protected resources from the protection instance.</li></ul><p>Default value: APPEND</p>
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Resources(self):
        r"""<p>Protected resources, which must be in the six-segment resource format. The specific formats are as follows:<ul><li>CVM: <code>qcs::cvm:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>Lighthouse: <code>qcs::lighthouse:${region}:uin/${uin}:instance/${InstanceId}</code></li><li>CLB: <code>qcs::clb:${region}:uin/${uin}:clb/${LoadBalancerId}</code></li><li>EIP: <code>qcs::cvm:${region}:uin/${uin}:eip/${AddressId}</code></li><li>WAF: <code>qcs::waf:${region}:uin/${uin}:waf/${InstanceId}</code></li><li>EdgeOne domain: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/Domain/${Domain}</code></li><li>EdgeOne L4 proxy: <code>qcs::teo::uin/${uin}:zone/${ZoneId}/L4Proxy/${InstanceId}</code></li></ul></p><p>For valid values, see <a href="https://www.tencentcloud.com/document/product/598/67350?from_cn_redirect=1">CAM-supported APIs</a></p>
        :rtype: list of str
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources

    @property
    def ConflictStrategy(self):
        r"""<p>Conflict policy.</p><p>Valid values:</p><ul><li>REJECT: Rejects the operation if any protected resource already exists in another protection instance.</li><li>FORCE: Forcibly adds the protected resource to the current instance if it already exists in another protection instance.</li></ul><p>Default value: REJECT</p>
        :rtype: str
        """
        return self._ConflictStrategy

    @ConflictStrategy.setter
    def ConflictStrategy(self, ConflictStrategy):
        self._ConflictStrategy = ConflictStrategy


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        self._Mode = params.get("Mode")
        self._Resources = params.get("Resources")
        self._ConflictStrategy = params.get("ConflictStrategy")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyProtectionResourceResponse(AbstractModel):
    r"""ModifyProtectionResource response structure.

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


class ModifyProtectionResponse(AbstractModel):
    r"""ModifyProtection response structure.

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


class PacketFilterCondition(AbstractModel):
    r"""Packet matching condition.

    """

    def __init__(self):
        r"""
        :param _MatchBegin: <p>Start position of packet matching.</p><p>Valid values:</p><ul><li>ip_header: Match from the IP header.</li><li>transport_header: Match from the TCP/UDP header.</li><li>payload: Match from the application-layer payload.</li></ul>
        :type MatchBegin: str
        :param _Content: <p>Packet matching content.</p>
        :type Content: :class:`tencentcloud.antiddos.v20250903.models.PacketMatchContent`
        """
        self._MatchBegin = None
        self._Content = None

    @property
    def MatchBegin(self):
        r"""<p>Start position of packet matching.</p><p>Valid values:</p><ul><li>ip_header: Match from the IP header.</li><li>transport_header: Match from the TCP/UDP header.</li><li>payload: Match from the application-layer payload.</li></ul>
        :rtype: str
        """
        return self._MatchBegin

    @MatchBegin.setter
    def MatchBegin(self, MatchBegin):
        self._MatchBegin = MatchBegin

    @property
    def Content(self):
        r"""<p>Packet matching content.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PacketMatchContent`
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content


    def _deserialize(self, params):
        self._MatchBegin = params.get("MatchBegin")
        if params.get("Content") is not None:
            self._Content = PacketMatchContent()
            self._Content._deserialize(params.get("Content"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PacketFilterRule(AbstractModel):
    r"""Feature filtering rule.

    """

    def __init__(self):
        r"""
        :param _Action: <p>Action to perform after a match.</p><p>Valid values:</p><ul><li>drop: Drop the traffic.</li><li>allow: Allow the traffic.</li><li>drop_and_block: Drop the traffic and block the source.</li><li>forward: Continue protection, that is, continue to execute the next protection sub-policy instead of other rules in feature filtering.</li></ul>
        :type Action: str
        :param _Protocol: <p>Protocol type.</p><p>Valid values:</p><ul><li>tcp: TCP protocol.</li><li>udp: UDP protocol.</li><li>all: All protocols.</li></ul>
        :type Protocol: str
        :param _PacketSizeRange: <p>Packet length range.</p>
        :type PacketSizeRange: :class:`tencentcloud.antiddos.v20250903.models.SizeRange`
        :param _SourcePortRange: <p>Source port range.</p>
        :type SourcePortRange: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        :param _DestinationPortRange: <p>Destination port range.</p>
        :type DestinationPortRange: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        :param _PacketFilterConditions: <p>List of packet matching conditions.</p>
        :type PacketFilterConditions: list of PacketFilterCondition
        """
        self._Action = None
        self._Protocol = None
        self._PacketSizeRange = None
        self._SourcePortRange = None
        self._DestinationPortRange = None
        self._PacketFilterConditions = None

    @property
    def Action(self):
        r"""<p>Action to perform after a match.</p><p>Valid values:</p><ul><li>drop: Drop the traffic.</li><li>allow: Allow the traffic.</li><li>drop_and_block: Drop the traffic and block the source.</li><li>forward: Continue protection, that is, continue to execute the next protection sub-policy instead of other rules in feature filtering.</li></ul>
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def Protocol(self):
        r"""<p>Protocol type.</p><p>Valid values:</p><ul><li>tcp: TCP protocol.</li><li>udp: UDP protocol.</li><li>all: All protocols.</li></ul>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def PacketSizeRange(self):
        r"""<p>Packet length range.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.SizeRange`
        """
        return self._PacketSizeRange

    @PacketSizeRange.setter
    def PacketSizeRange(self, PacketSizeRange):
        self._PacketSizeRange = PacketSizeRange

    @property
    def SourcePortRange(self):
        r"""<p>Source port range.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        """
        return self._SourcePortRange

    @SourcePortRange.setter
    def SourcePortRange(self, SourcePortRange):
        self._SourcePortRange = SourcePortRange

    @property
    def DestinationPortRange(self):
        r"""<p>Destination port range.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        """
        return self._DestinationPortRange

    @DestinationPortRange.setter
    def DestinationPortRange(self, DestinationPortRange):
        self._DestinationPortRange = DestinationPortRange

    @property
    def PacketFilterConditions(self):
        r"""<p>List of packet matching conditions.</p>
        :rtype: list of PacketFilterCondition
        """
        return self._PacketFilterConditions

    @PacketFilterConditions.setter
    def PacketFilterConditions(self, PacketFilterConditions):
        self._PacketFilterConditions = PacketFilterConditions


    def _deserialize(self, params):
        self._Action = params.get("Action")
        self._Protocol = params.get("Protocol")
        if params.get("PacketSizeRange") is not None:
            self._PacketSizeRange = SizeRange()
            self._PacketSizeRange._deserialize(params.get("PacketSizeRange"))
        if params.get("SourcePortRange") is not None:
            self._SourcePortRange = PortRange()
            self._SourcePortRange._deserialize(params.get("SourcePortRange"))
        if params.get("DestinationPortRange") is not None:
            self._DestinationPortRange = PortRange()
            self._DestinationPortRange._deserialize(params.get("DestinationPortRange"))
        if params.get("PacketFilterConditions") is not None:
            self._PacketFilterConditions = []
            for item in params.get("PacketFilterConditions"):
                obj = PacketFilterCondition()
                obj._deserialize(item)
                self._PacketFilterConditions.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PacketFilterRules(AbstractModel):
    r"""List of feature filtering rules.

    """

    def __init__(self):
        r"""
        :param _Rules: <p>List of feature filtering rules.</p>
        :type Rules: list of PacketFilterRule
        """
        self._Rules = None

    @property
    def Rules(self):
        r"""<p>List of feature filtering rules.</p>
        :rtype: list of PacketFilterRule
        """
        return self._Rules

    @Rules.setter
    def Rules(self, Rules):
        self._Rules = Rules


    def _deserialize(self, params):
        if params.get("Rules") is not None:
            self._Rules = []
            for item in params.get("Rules"):
                obj = PacketFilterRule()
                obj._deserialize(item)
                self._Rules.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PacketMatchContent(AbstractModel):
    r"""Packet matching content.

    """

    def __init__(self):
        r"""
        :param _Type: <p>Format type of the match Value.</p><p>Valid values:</p><ul><li>string: Plaintext string.</li><li>hex: Hexadecimal string.</li></ul>
        :type Type: str
        :param _Value: <p>Match value. When Type=string, it is a plaintext string, for example, <code>GET /index</code>; When Type=hex, it is a hexadecimal string, for example, <code>0x7e2f68656c6c6f</code>.</p>
        :type Value: str
        :param _Offset: <p>Match start offset, calculated from the match start position (MatchBegin).</p><p>Value range: [0, 1500]</p><p>Unit: byte</p>
        :type Offset: int
        :param _Depth: <p>Inspection depth, that is, the maximum number of bytes to inspect starting from Offset.</p><p>Value range: [0, 1500]</p><p>Unit: byte</p>
        :type Depth: int
        """
        self._Type = None
        self._Value = None
        self._Offset = None
        self._Depth = None

    @property
    def Type(self):
        r"""<p>Format type of the match Value.</p><p>Valid values:</p><ul><li>string: Plaintext string.</li><li>hex: Hexadecimal string.</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Value(self):
        r"""<p>Match value. When Type=string, it is a plaintext string, for example, <code>GET /index</code>; When Type=hex, it is a hexadecimal string, for example, <code>0x7e2f68656c6c6f</code>.</p>
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Offset(self):
        r"""<p>Match start offset, calculated from the match start position (MatchBegin).</p><p>Value range: [0, 1500]</p><p>Unit: byte</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Depth(self):
        r"""<p>Inspection depth, that is, the maximum number of bytes to inspect starting from Offset.</p><p>Value range: [0, 1500]</p><p>Unit: byte</p>
        :rtype: int
        """
        return self._Depth

    @Depth.setter
    def Depth(self, Depth):
        self._Depth = Depth


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Value = params.get("Value")
        self._Offset = params.get("Offset")
        self._Depth = params.get("Depth")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PortACLRule(AbstractModel):
    r"""Port filtering rules.

    """

    def __init__(self):
        r"""
        :param _SourcePortRange: <p>Source port range.</p>
        :type SourcePortRange: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        :param _DestinationPortRange: <p>Destination port range.</p>
        :type DestinationPortRange: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        :param _Protocol: <p>Protocol type.</p><p>Valid values:</p><ul><li>all: All protocols.</li><li>tcp: TCP protocol.</li><li>udp: UDP protocol.</li></ul>
        :type Protocol: str
        :param _Action: <p>Action.</p><p>Valid values:</p><ul><li>drop: Drop.</li><li>allow: Allow.</li><li>forward: Continue protection, that is, continue to execute the next protection sub-policy module instead of other rules in port filtering.</li></ul>
        :type Action: str
        """
        self._SourcePortRange = None
        self._DestinationPortRange = None
        self._Protocol = None
        self._Action = None

    @property
    def SourcePortRange(self):
        r"""<p>Source port range.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        """
        return self._SourcePortRange

    @SourcePortRange.setter
    def SourcePortRange(self, SourcePortRange):
        self._SourcePortRange = SourcePortRange

    @property
    def DestinationPortRange(self):
        r"""<p>Destination port range.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PortRange`
        """
        return self._DestinationPortRange

    @DestinationPortRange.setter
    def DestinationPortRange(self, DestinationPortRange):
        self._DestinationPortRange = DestinationPortRange

    @property
    def Protocol(self):
        r"""<p>Protocol type.</p><p>Valid values:</p><ul><li>all: All protocols.</li><li>tcp: TCP protocol.</li><li>udp: UDP protocol.</li></ul>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def Action(self):
        r"""<p>Action.</p><p>Valid values:</p><ul><li>drop: Drop.</li><li>allow: Allow.</li><li>forward: Continue protection, that is, continue to execute the next protection sub-policy module instead of other rules in port filtering.</li></ul>
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action


    def _deserialize(self, params):
        if params.get("SourcePortRange") is not None:
            self._SourcePortRange = PortRange()
            self._SourcePortRange._deserialize(params.get("SourcePortRange"))
        if params.get("DestinationPortRange") is not None:
            self._DestinationPortRange = PortRange()
            self._DestinationPortRange._deserialize(params.get("DestinationPortRange"))
        self._Protocol = params.get("Protocol")
        self._Action = params.get("Action")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PortACLRules(AbstractModel):
    r"""List of port filtering rules.

    """

    def __init__(self):
        r"""
        :param _Rules: <p>List of port filtering rules.</p>
        :type Rules: list of PortACLRule
        """
        self._Rules = None

    @property
    def Rules(self):
        r"""<p>List of port filtering rules.</p>
        :rtype: list of PortACLRule
        """
        return self._Rules

    @Rules.setter
    def Rules(self, Rules):
        self._Rules = Rules


    def _deserialize(self, params):
        if params.get("Rules") is not None:
            self._Rules = []
            for item in params.get("Rules"):
                obj = PortACLRule()
                obj._deserialize(item)
                self._Rules.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PortRange(AbstractModel):
    r"""Port range.

    """

    def __init__(self):
        r"""
        :param _FromPort: <p>Start port.</p><p>Value range: [1, 65535]</p><p>When it is the same as <code>ToPort</code>, it indicates a single port.</p>
        :type FromPort: int
        :param _ToPort: <p>End port.</p><p>Value range: [1, 65535]</p>
        :type ToPort: int
        """
        self._FromPort = None
        self._ToPort = None

    @property
    def FromPort(self):
        r"""<p>Start port.</p><p>Value range: [1, 65535]</p><p>When it is the same as <code>ToPort</code>, it indicates a single port.</p>
        :rtype: int
        """
        return self._FromPort

    @FromPort.setter
    def FromPort(self, FromPort):
        self._FromPort = FromPort

    @property
    def ToPort(self):
        r"""<p>End port.</p><p>Value range: [1, 65535]</p>
        :rtype: int
        """
        return self._ToPort

    @ToPort.setter
    def ToPort(self, ToPort):
        self._ToPort = ToPort


    def _deserialize(self, params):
        self._FromPort = params.get("FromPort")
        self._ToPort = params.get("ToPort")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProtectionFilter(AbstractModel):
    r"""Used to filter query results by specified fields, such as protection instance ID, name, and status. Multiple filters are combined with a logical AND relationship. Multiple Values within the same Filter are combined with a logical OR relationship.

    """

    def __init__(self):
        r"""
        :param _Name: <p>Name of the field to filter by.</p>
        :type Name: str
        :param _Values: <p>Filter value of the corresponding field.</p>
        :type Values: list of str
        :param _Fuzzy: <p>Whether to enable fuzzy query.</p>
        :type Fuzzy: bool
        """
        self._Name = None
        self._Values = None
        self._Fuzzy = None

    @property
    def Name(self):
        r"""<p>Name of the field to filter by.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""<p>Filter value of the corresponding field.</p>
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values

    @property
    def Fuzzy(self):
        r"""<p>Whether to enable fuzzy query.</p>
        :rtype: bool
        """
        return self._Fuzzy

    @Fuzzy.setter
    def Fuzzy(self, Fuzzy):
        self._Fuzzy = Fuzzy


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        self._Fuzzy = params.get("Fuzzy")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProtectionInfo(AbstractModel):
    r"""DDoS protection instance information.

    """

    def __init__(self):
        r"""
        :param _ProtectionId: <p>ID of the protection instance.</p>
        :type ProtectionId: str
        :param _Name: <p>Name of the protection instance.</p>
        :type Name: str
        :param _ProtectionLevel: <p>Protection level of the protection instance.</p><p>Valid values:</p><ul><li>advanced: Advanced protection;</li><li>ultimate: Ultimate protection.</li></ul>
        :type ProtectionLevel: str
        :param _Status: <p>Status of the protection instance.</p><p>Valid values:</p><ul><li>protecting: Protecting;</li><li>processing: Processing;</li><li>disabling: Disabling;</li><li>disabled: Disabled.</li></ul>
        :type Status: str
        :param _Tags: <p>List of resource tags.</p>
        :type Tags: list of TagInfo
        :param _ResourceCount: <p>Number of protected resources in the protection instance.</p>
        :type ResourceCount: int
        """
        self._ProtectionId = None
        self._Name = None
        self._ProtectionLevel = None
        self._Status = None
        self._Tags = None
        self._ResourceCount = None

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId

    @property
    def Name(self):
        r"""<p>Name of the protection instance.</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ProtectionLevel(self):
        r"""<p>Protection level of the protection instance.</p><p>Valid values:</p><ul><li>advanced: Advanced protection;</li><li>ultimate: Ultimate protection.</li></ul>
        :rtype: str
        """
        return self._ProtectionLevel

    @ProtectionLevel.setter
    def ProtectionLevel(self, ProtectionLevel):
        self._ProtectionLevel = ProtectionLevel

    @property
    def Status(self):
        r"""<p>Status of the protection instance.</p><p>Valid values:</p><ul><li>protecting: Protecting;</li><li>processing: Processing;</li><li>disabling: Disabling;</li><li>disabled: Disabled.</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Tags(self):
        r"""<p>List of resource tags.</p>
        :rtype: list of TagInfo
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def ResourceCount(self):
        r"""<p>Number of protected resources in the protection instance.</p>
        :rtype: int
        """
        return self._ResourceCount

    @ResourceCount.setter
    def ResourceCount(self, ResourceCount):
        self._ResourceCount = ResourceCount


    def _deserialize(self, params):
        self._ProtectionId = params.get("ProtectionId")
        self._Name = params.get("Name")
        self._ProtectionLevel = params.get("ProtectionLevel")
        self._Status = params.get("Status")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = TagInfo()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._ResourceCount = params.get("ResourceCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProtectionPolicy(AbstractModel):
    r"""L3/4 DDoS protection policy of the protection instance.

    """

    def __init__(self):
        r"""
        :param _DefaultProtection: <p>Default protection configuration.</p>
        :type DefaultProtection: :class:`tencentcloud.antiddos.v20250903.models.DefaultProtectionConfig`
        :param _IPACLRules: <p>List of IP allowlist and blocklist rules.</p>
        :type IPACLRules: :class:`tencentcloud.antiddos.v20250903.models.IPACLRules`
        :param _PortACLRules: <p>List of port filtering rules.</p>
        :type PortACLRules: :class:`tencentcloud.antiddos.v20250903.models.PortACLRules`
        :param _SpeedLimitRules: <p>List of rate limiting rules.</p>
        :type SpeedLimitRules: :class:`tencentcloud.antiddos.v20250903.models.SpeedLimitRules`
        :param _PacketFilterRules: <p>List of packet feature filtering rules.</p>
        :type PacketFilterRules: :class:`tencentcloud.antiddos.v20250903.models.PacketFilterRules`
        :param _GeoBlocking: <p>Region blocking configuration.</p>
        :type GeoBlocking: :class:`tencentcloud.antiddos.v20250903.models.GeoBlockingConfig`
        :param _ProtocolBlocking: <p>Protocol blocking configuration.</p>
        :type ProtocolBlocking: :class:`tencentcloud.antiddos.v20250903.models.ProtocolBlockingConfig`
        :param _ConnectionProtection: <p>Connection attack protection configuration.</p>
        :type ConnectionProtection: :class:`tencentcloud.antiddos.v20250903.models.ConnectionProtectionConfig`
        :param _TrafficSignature: <p>Traffic signature configuration.</p>
        :type TrafficSignature: :class:`tencentcloud.antiddos.v20250903.models.TrafficSignatureConfig`
        """
        self._DefaultProtection = None
        self._IPACLRules = None
        self._PortACLRules = None
        self._SpeedLimitRules = None
        self._PacketFilterRules = None
        self._GeoBlocking = None
        self._ProtocolBlocking = None
        self._ConnectionProtection = None
        self._TrafficSignature = None

    @property
    def DefaultProtection(self):
        r"""<p>Default protection configuration.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DefaultProtectionConfig`
        """
        return self._DefaultProtection

    @DefaultProtection.setter
    def DefaultProtection(self, DefaultProtection):
        self._DefaultProtection = DefaultProtection

    @property
    def IPACLRules(self):
        r"""<p>List of IP allowlist and blocklist rules.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.IPACLRules`
        """
        return self._IPACLRules

    @IPACLRules.setter
    def IPACLRules(self, IPACLRules):
        self._IPACLRules = IPACLRules

    @property
    def PortACLRules(self):
        r"""<p>List of port filtering rules.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PortACLRules`
        """
        return self._PortACLRules

    @PortACLRules.setter
    def PortACLRules(self, PortACLRules):
        self._PortACLRules = PortACLRules

    @property
    def SpeedLimitRules(self):
        r"""<p>List of rate limiting rules.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.SpeedLimitRules`
        """
        return self._SpeedLimitRules

    @SpeedLimitRules.setter
    def SpeedLimitRules(self, SpeedLimitRules):
        self._SpeedLimitRules = SpeedLimitRules

    @property
    def PacketFilterRules(self):
        r"""<p>List of packet feature filtering rules.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.PacketFilterRules`
        """
        return self._PacketFilterRules

    @PacketFilterRules.setter
    def PacketFilterRules(self, PacketFilterRules):
        self._PacketFilterRules = PacketFilterRules

    @property
    def GeoBlocking(self):
        r"""<p>Region blocking configuration.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.GeoBlockingConfig`
        """
        return self._GeoBlocking

    @GeoBlocking.setter
    def GeoBlocking(self, GeoBlocking):
        self._GeoBlocking = GeoBlocking

    @property
    def ProtocolBlocking(self):
        r"""<p>Protocol blocking configuration.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ProtocolBlockingConfig`
        """
        return self._ProtocolBlocking

    @ProtocolBlocking.setter
    def ProtocolBlocking(self, ProtocolBlocking):
        self._ProtocolBlocking = ProtocolBlocking

    @property
    def ConnectionProtection(self):
        r"""<p>Connection attack protection configuration.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ConnectionProtectionConfig`
        """
        return self._ConnectionProtection

    @ConnectionProtection.setter
    def ConnectionProtection(self, ConnectionProtection):
        self._ConnectionProtection = ConnectionProtection

    @property
    def TrafficSignature(self):
        r"""<p>Traffic signature configuration.</p>
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.TrafficSignatureConfig`
        """
        return self._TrafficSignature

    @TrafficSignature.setter
    def TrafficSignature(self, TrafficSignature):
        self._TrafficSignature = TrafficSignature


    def _deserialize(self, params):
        if params.get("DefaultProtection") is not None:
            self._DefaultProtection = DefaultProtectionConfig()
            self._DefaultProtection._deserialize(params.get("DefaultProtection"))
        if params.get("IPACLRules") is not None:
            self._IPACLRules = IPACLRules()
            self._IPACLRules._deserialize(params.get("IPACLRules"))
        if params.get("PortACLRules") is not None:
            self._PortACLRules = PortACLRules()
            self._PortACLRules._deserialize(params.get("PortACLRules"))
        if params.get("SpeedLimitRules") is not None:
            self._SpeedLimitRules = SpeedLimitRules()
            self._SpeedLimitRules._deserialize(params.get("SpeedLimitRules"))
        if params.get("PacketFilterRules") is not None:
            self._PacketFilterRules = PacketFilterRules()
            self._PacketFilterRules._deserialize(params.get("PacketFilterRules"))
        if params.get("GeoBlocking") is not None:
            self._GeoBlocking = GeoBlockingConfig()
            self._GeoBlocking._deserialize(params.get("GeoBlocking"))
        if params.get("ProtocolBlocking") is not None:
            self._ProtocolBlocking = ProtocolBlockingConfig()
            self._ProtocolBlocking._deserialize(params.get("ProtocolBlocking"))
        if params.get("ConnectionProtection") is not None:
            self._ConnectionProtection = ConnectionProtectionConfig()
            self._ConnectionProtection._deserialize(params.get("ConnectionProtection"))
        if params.get("TrafficSignature") is not None:
            self._TrafficSignature = TrafficSignatureConfig()
            self._TrafficSignature._deserialize(params.get("TrafficSignature"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProtocolBlockingConfig(AbstractModel):
    r"""Protocol blocking configuration.

    """

    def __init__(self):
        r"""
        :param _TCPProtocol: <p>TCP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :type TCPProtocol: str
        :param _UDPProtocol: <p>UDP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :type UDPProtocol: str
        :param _ICMPProtocol: <p>ICMP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :type ICMPProtocol: str
        :param _OtherProtocol: <p>Blocking of other protocols (protocols other than TCP/UDP/ICMP).</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :type OtherProtocol: str
        """
        self._TCPProtocol = None
        self._UDPProtocol = None
        self._ICMPProtocol = None
        self._OtherProtocol = None

    @property
    def TCPProtocol(self):
        r"""<p>TCP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :rtype: str
        """
        return self._TCPProtocol

    @TCPProtocol.setter
    def TCPProtocol(self, TCPProtocol):
        self._TCPProtocol = TCPProtocol

    @property
    def UDPProtocol(self):
        r"""<p>UDP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :rtype: str
        """
        return self._UDPProtocol

    @UDPProtocol.setter
    def UDPProtocol(self, UDPProtocol):
        self._UDPProtocol = UDPProtocol

    @property
    def ICMPProtocol(self):
        r"""<p>ICMP protocol blocking.</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :rtype: str
        """
        return self._ICMPProtocol

    @ICMPProtocol.setter
    def ICMPProtocol(self, ICMPProtocol):
        self._ICMPProtocol = ICMPProtocol

    @property
    def OtherProtocol(self):
        r"""<p>Blocking of other protocols (protocols other than TCP/UDP/ICMP).</p><p>Valid values:</p><ul><li>on: Enable</li><li>off: Disable</li></ul>
        :rtype: str
        """
        return self._OtherProtocol

    @OtherProtocol.setter
    def OtherProtocol(self, OtherProtocol):
        self._OtherProtocol = OtherProtocol


    def _deserialize(self, params):
        self._TCPProtocol = params.get("TCPProtocol")
        self._UDPProtocol = params.get("UDPProtocol")
        self._ICMPProtocol = params.get("ICMPProtocol")
        self._OtherProtocol = params.get("OtherProtocol")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceInfo(AbstractModel):
    r"""Detailed information of the protected resource.

    """

    def __init__(self):
        r"""
        :param _Resource: <p>Six-segment resource identifier of the protected resource.</p>
        :type Resource: str
        :param _ResourceType: <p>Protected resource type.</p><p>Valid values:</p><ul><li>cvm: Cloud Virtual Machine</li><li>lighthouse: Lighthouse</li><li>clb: Cloud Load Balancer</li><li>eip: Elastic IP</li><li>waf: Web Application Firewall</li><li>teo_l7_domain: EdgeOne domain</li><li>teo_l4_proxy: EdgeOne L4 proxy</li></ul>
        :type ResourceType: str
        :param _Status: <p>Protection status of the protected resource.</p><p>Valid values:</p><ul><li>protecting: Protection in progress</li><li>processing: Protection change in progress</li><li>disabling: Protection being disabled</li><li>disabled: Protection disabled</li><li>process_failed: Protection change failed</li><li>disabled_failed: Protection disabling failed</li></ul>
        :type Status: str
        :param _Region: <p>Region to which the protected resource belongs, for example, <code>ap-beijing</code>.</p><p>If the resource type is EdgeOne-related, valid values of Region are as follows:</p><ul><li>global: Global area.</li><li>mainland: Chinese mainland area.</li><li>overseas: Global area (excluding the Chinese mainland).</li></ul>
        :type Region: str
        :param _PublicAddresses: <p>Public access address.</p><ul><li>If the resource type is a cloud asset that provides access through a public IP, the corresponding public IP is returned.</li><li>If the resource type is a cloud asset that provides access through a domain name, the corresponding domain name is returned, for example, <a href="https://www.tencentcloud.com/document/product/214/86948?from_cn_redirect=1">domain-based load balancer instances</a>.</li><li>If the resource type is an EdgeOne L4 proxy or L7 domain, this field is not returned.</li></ul>
        :type PublicAddresses: list of str
        """
        self._Resource = None
        self._ResourceType = None
        self._Status = None
        self._Region = None
        self._PublicAddresses = None

    @property
    def Resource(self):
        r"""<p>Six-segment resource identifier of the protected resource.</p>
        :rtype: str
        """
        return self._Resource

    @Resource.setter
    def Resource(self, Resource):
        self._Resource = Resource

    @property
    def ResourceType(self):
        r"""<p>Protected resource type.</p><p>Valid values:</p><ul><li>cvm: Cloud Virtual Machine</li><li>lighthouse: Lighthouse</li><li>clb: Cloud Load Balancer</li><li>eip: Elastic IP</li><li>waf: Web Application Firewall</li><li>teo_l7_domain: EdgeOne domain</li><li>teo_l4_proxy: EdgeOne L4 proxy</li></ul>
        :rtype: str
        """
        return self._ResourceType

    @ResourceType.setter
    def ResourceType(self, ResourceType):
        self._ResourceType = ResourceType

    @property
    def Status(self):
        r"""<p>Protection status of the protected resource.</p><p>Valid values:</p><ul><li>protecting: Protection in progress</li><li>processing: Protection change in progress</li><li>disabling: Protection being disabled</li><li>disabled: Protection disabled</li><li>process_failed: Protection change failed</li><li>disabled_failed: Protection disabling failed</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Region(self):
        r"""<p>Region to which the protected resource belongs, for example, <code>ap-beijing</code>.</p><p>If the resource type is EdgeOne-related, valid values of Region are as follows:</p><ul><li>global: Global area.</li><li>mainland: Chinese mainland area.</li><li>overseas: Global area (excluding the Chinese mainland).</li></ul>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def PublicAddresses(self):
        r"""<p>Public access address.</p><ul><li>If the resource type is a cloud asset that provides access through a public IP, the corresponding public IP is returned.</li><li>If the resource type is a cloud asset that provides access through a domain name, the corresponding domain name is returned, for example, <a href="https://www.tencentcloud.com/document/product/214/86948?from_cn_redirect=1">domain-based load balancer instances</a>.</li><li>If the resource type is an EdgeOne L4 proxy or L7 domain, this field is not returned.</li></ul>
        :rtype: list of str
        """
        return self._PublicAddresses

    @PublicAddresses.setter
    def PublicAddresses(self, PublicAddresses):
        self._PublicAddresses = PublicAddresses


    def _deserialize(self, params):
        self._Resource = params.get("Resource")
        self._ResourceType = params.get("ResourceType")
        self._Status = params.get("Status")
        self._Region = params.get("Region")
        self._PublicAddresses = params.get("PublicAddresses")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ResourceProtection(AbstractModel):
    r"""Protected resources and their bound protection instances.

    """

    def __init__(self):
        r"""
        :param _Resource: <p>Six-segment resource identifier of the protected resource.</p>
        :type Resource: str
        :param _ProtectionId: <p>ID of the protection instance bound to the resource.</p>
        :type ProtectionId: str
        """
        self._Resource = None
        self._ProtectionId = None

    @property
    def Resource(self):
        r"""<p>Six-segment resource identifier of the protected resource.</p>
        :rtype: str
        """
        return self._Resource

    @Resource.setter
    def Resource(self, Resource):
        self._Resource = Resource

    @property
    def ProtectionId(self):
        r"""<p>ID of the protection instance bound to the resource.</p>
        :rtype: str
        """
        return self._ProtectionId

    @ProtectionId.setter
    def ProtectionId(self, ProtectionId):
        self._ProtectionId = ProtectionId


    def _deserialize(self, params):
        self._Resource = params.get("Resource")
        self._ProtectionId = params.get("ProtectionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SizeRange(AbstractModel):
    r"""Value range.

    """

    def __init__(self):
        r"""
        :param _Min: <p>Minimum value.</p><p>When it is equal to <code>Max</code>, it indicates a single value.</p>
        :type Min: int
        :param _Max: <p>Maximum value.</p>
        :type Max: int
        """
        self._Min = None
        self._Max = None

    @property
    def Min(self):
        r"""<p>Minimum value.</p><p>When it is equal to <code>Max</code>, it indicates a single value.</p>
        :rtype: int
        """
        return self._Min

    @Min.setter
    def Min(self, Min):
        self._Min = Min

    @property
    def Max(self):
        r"""<p>Maximum value.</p>
        :rtype: int
        """
        return self._Max

    @Max.setter
    def Max(self, Max):
        self._Max = Max


    def _deserialize(self, params):
        self._Min = params.get("Min")
        self._Max = params.get("Max")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpeedLimitRule(AbstractModel):
    r"""Port rate limiting rule.

    """

    def __init__(self):
        r"""
        :param _IPProtocolNumbers: <p>IP protocol number. For valid values, see <a href="https://en.wikipedia.org/wiki/List_of_IP_protocol_numbers">List of IP protocol numbers</a>.</p><p>Format: a number in the range of 0-255. A single IP protocol number or an IP protocol number range is supported.</p><p><code>0-255</code> indicates all protocols.</p>
        :type IPProtocolNumbers: list of str
        :param _DestinationPortRanges: <p>List of destination port ranges.</p>
        :type DestinationPortRanges: list of PortRange
        :param _Mode: <p>Rate limiting aggregation dimension.</p><p>Valid values:</p><ul><li>destination_ip: Aggregates by destination IP.</li><li>source_destination_ip: Aggregates by source IP + destination IP.</li></ul>
        :type Mode: str
        :param _BandwidthLimit: <p>Traffic bandwidth limit.</p><p>Value range: [0, 4294967295]</p><p>Unit: bps</p><p>0 indicates no limit. At least one of BandwidthLimit and PacketRateLimit must be set to a value greater than 0.</p>
        :type BandwidthLimit: int
        :param _PacketRateLimit: <p>Packet rate limit.</p><p>Value range: [0, 4294967295]</p><p>Unit: pps</p><p>0 indicates no limit. At least one of BandwidthLimit and PacketRateLimit must be set to a value greater than 0.</p>
        :type PacketRateLimit: int
        """
        self._IPProtocolNumbers = None
        self._DestinationPortRanges = None
        self._Mode = None
        self._BandwidthLimit = None
        self._PacketRateLimit = None

    @property
    def IPProtocolNumbers(self):
        r"""<p>IP protocol number. For valid values, see <a href="https://en.wikipedia.org/wiki/List_of_IP_protocol_numbers">List of IP protocol numbers</a>.</p><p>Format: a number in the range of 0-255. A single IP protocol number or an IP protocol number range is supported.</p><p><code>0-255</code> indicates all protocols.</p>
        :rtype: list of str
        """
        return self._IPProtocolNumbers

    @IPProtocolNumbers.setter
    def IPProtocolNumbers(self, IPProtocolNumbers):
        self._IPProtocolNumbers = IPProtocolNumbers

    @property
    def DestinationPortRanges(self):
        r"""<p>List of destination port ranges.</p>
        :rtype: list of PortRange
        """
        return self._DestinationPortRanges

    @DestinationPortRanges.setter
    def DestinationPortRanges(self, DestinationPortRanges):
        self._DestinationPortRanges = DestinationPortRanges

    @property
    def Mode(self):
        r"""<p>Rate limiting aggregation dimension.</p><p>Valid values:</p><ul><li>destination_ip: Aggregates by destination IP.</li><li>source_destination_ip: Aggregates by source IP + destination IP.</li></ul>
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def BandwidthLimit(self):
        r"""<p>Traffic bandwidth limit.</p><p>Value range: [0, 4294967295]</p><p>Unit: bps</p><p>0 indicates no limit. At least one of BandwidthLimit and PacketRateLimit must be set to a value greater than 0.</p>
        :rtype: int
        """
        return self._BandwidthLimit

    @BandwidthLimit.setter
    def BandwidthLimit(self, BandwidthLimit):
        self._BandwidthLimit = BandwidthLimit

    @property
    def PacketRateLimit(self):
        r"""<p>Packet rate limit.</p><p>Value range: [0, 4294967295]</p><p>Unit: pps</p><p>0 indicates no limit. At least one of BandwidthLimit and PacketRateLimit must be set to a value greater than 0.</p>
        :rtype: int
        """
        return self._PacketRateLimit

    @PacketRateLimit.setter
    def PacketRateLimit(self, PacketRateLimit):
        self._PacketRateLimit = PacketRateLimit


    def _deserialize(self, params):
        self._IPProtocolNumbers = params.get("IPProtocolNumbers")
        if params.get("DestinationPortRanges") is not None:
            self._DestinationPortRanges = []
            for item in params.get("DestinationPortRanges"):
                obj = PortRange()
                obj._deserialize(item)
                self._DestinationPortRanges.append(obj)
        self._Mode = params.get("Mode")
        self._BandwidthLimit = params.get("BandwidthLimit")
        self._PacketRateLimit = params.get("PacketRateLimit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpeedLimitRules(AbstractModel):
    r"""List of port rate limiting rules.

    """

    def __init__(self):
        r"""
        :param _Rules: <p>List of port rate limiting rules.</p>
        :type Rules: list of SpeedLimitRule
        """
        self._Rules = None

    @property
    def Rules(self):
        r"""<p>List of port rate limiting rules.</p>
        :rtype: list of SpeedLimitRule
        """
        return self._Rules

    @Rules.setter
    def Rules(self, Rules):
        self._Rules = Rules


    def _deserialize(self, params):
        if params.get("Rules") is not None:
            self._Rules = []
            for item in params.get("Rules"):
                obj = SpeedLimitRule()
                obj._deserialize(item)
                self._Rules.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagInfo(AbstractModel):
    r"""Tag configuration.

    """

    def __init__(self):
        r"""
        :param _TagKey: <p>Tag key.</p>
        :type TagKey: str
        :param _TagValue: <p>Tag value.</p>
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""<p>Tag key.</p>
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""<p>Tag value.</p>
        :rtype: str
        """
        return self._TagValue

    @TagValue.setter
    def TagValue(self, TagValue):
        self._TagValue = TagValue


    def _deserialize(self, params):
        self._TagKey = params.get("TagKey")
        self._TagValue = params.get("TagValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TrafficSignatureConfig(AbstractModel):
    r"""Traffic signature verification configuration.

    """

    def __init__(self):
        r"""
        :param _Switch: <p>Switch for traffic signature configuration.</p>
        :type Switch: str
        :param _TrafficSignatureKeys: <p>Traffic signature key.</p>
        :type TrafficSignatureKeys: list of str
        :param _UdpCheckPortRanges: <p>Port range for UDP protocol verification. Multiple ports or port ranges are supported.</p>
        :type UdpCheckPortRanges: list of PortRange
        :param _TcpCheckPortRanges: <p>Port range for TCP protocol verification. Multiple ports or port ranges are supported.</p>
        :type TcpCheckPortRanges: list of PortRange
        :param _UdpTrafficSignatureOffset: <p>Start offset of the signature in the packet payload for the UDP protocol. The offset ranges from 0 to 100 bytes. Default value: 0.</p>
        :type UdpTrafficSignatureOffset: int
        :param _TcpTrafficSignatureOffset: <p>Start offset of the signature in the packet payload for the TCP protocol. The offset ranges from 0 to 100 bytes. Default value: 0.</p>
        :type TcpTrafficSignatureOffset: int
        """
        self._Switch = None
        self._TrafficSignatureKeys = None
        self._UdpCheckPortRanges = None
        self._TcpCheckPortRanges = None
        self._UdpTrafficSignatureOffset = None
        self._TcpTrafficSignatureOffset = None

    @property
    def Switch(self):
        r"""<p>Switch for traffic signature configuration.</p>
        :rtype: str
        """
        return self._Switch

    @Switch.setter
    def Switch(self, Switch):
        self._Switch = Switch

    @property
    def TrafficSignatureKeys(self):
        r"""<p>Traffic signature key.</p>
        :rtype: list of str
        """
        return self._TrafficSignatureKeys

    @TrafficSignatureKeys.setter
    def TrafficSignatureKeys(self, TrafficSignatureKeys):
        self._TrafficSignatureKeys = TrafficSignatureKeys

    @property
    def UdpCheckPortRanges(self):
        r"""<p>Port range for UDP protocol verification. Multiple ports or port ranges are supported.</p>
        :rtype: list of PortRange
        """
        return self._UdpCheckPortRanges

    @UdpCheckPortRanges.setter
    def UdpCheckPortRanges(self, UdpCheckPortRanges):
        self._UdpCheckPortRanges = UdpCheckPortRanges

    @property
    def TcpCheckPortRanges(self):
        r"""<p>Port range for TCP protocol verification. Multiple ports or port ranges are supported.</p>
        :rtype: list of PortRange
        """
        return self._TcpCheckPortRanges

    @TcpCheckPortRanges.setter
    def TcpCheckPortRanges(self, TcpCheckPortRanges):
        self._TcpCheckPortRanges = TcpCheckPortRanges

    @property
    def UdpTrafficSignatureOffset(self):
        r"""<p>Start offset of the signature in the packet payload for the UDP protocol. The offset ranges from 0 to 100 bytes. Default value: 0.</p>
        :rtype: int
        """
        return self._UdpTrafficSignatureOffset

    @UdpTrafficSignatureOffset.setter
    def UdpTrafficSignatureOffset(self, UdpTrafficSignatureOffset):
        self._UdpTrafficSignatureOffset = UdpTrafficSignatureOffset

    @property
    def TcpTrafficSignatureOffset(self):
        r"""<p>Start offset of the signature in the packet payload for the TCP protocol. The offset ranges from 0 to 100 bytes. Default value: 0.</p>
        :rtype: int
        """
        return self._TcpTrafficSignatureOffset

    @TcpTrafficSignatureOffset.setter
    def TcpTrafficSignatureOffset(self, TcpTrafficSignatureOffset):
        self._TcpTrafficSignatureOffset = TcpTrafficSignatureOffset


    def _deserialize(self, params):
        self._Switch = params.get("Switch")
        self._TrafficSignatureKeys = params.get("TrafficSignatureKeys")
        if params.get("UdpCheckPortRanges") is not None:
            self._UdpCheckPortRanges = []
            for item in params.get("UdpCheckPortRanges"):
                obj = PortRange()
                obj._deserialize(item)
                self._UdpCheckPortRanges.append(obj)
        if params.get("TcpCheckPortRanges") is not None:
            self._TcpCheckPortRanges = []
            for item in params.get("TcpCheckPortRanges"):
                obj = PortRange()
                obj._deserialize(item)
                self._TcpCheckPortRanges.append(obj)
        self._UdpTrafficSignatureOffset = params.get("UdpTrafficSignatureOffset")
        self._TcpTrafficSignatureOffset = params.get("TcpTrafficSignatureOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnblockResourcesRequest(AbstractModel):
    r"""UnblockResources request structure.

    """

    def __init__(self):
        r"""
        :param _Resources: <p>List of resources to apply for unblocking. Supports unblocking based on public IP. You can obtain detailed resource information of blocked resources through the DescribeDDoSBlockRecords API. Parameter example:</p><ul><li>Public IP: 117.175.94.230.</li></ul><p>Input parameter limit: Maximum list length is 10.</p>
        :type Resources: list of str
        """
        self._Resources = None

    @property
    def Resources(self):
        r"""<p>List of resources to apply for unblocking. Supports unblocking based on public IP. You can obtain detailed resource information of blocked resources through the DescribeDDoSBlockRecords API. Parameter example:</p><ul><li>Public IP: 117.175.94.230.</li></ul><p>Input parameter limit: Maximum list length is 10.</p>
        :rtype: list of str
        """
        return self._Resources

    @Resources.setter
    def Resources(self, Resources):
        self._Resources = Resources


    def _deserialize(self, params):
        self._Resources = params.get("Resources")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnblockResourcesResponse(AbstractModel):
    r"""UnblockResources response structure.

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