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

import json

from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.common.abstract_client import AbstractClient
from tencentcloud.antiddos.v20250903 import models


class AntiddosClient(AbstractClient):
    _apiVersion = '2025-09-03'
    _endpoint = 'antiddos.intl.tencentcloudapi.com'
    _service = 'antiddos'


    def CreateProtection(self, request):
        r"""<p>This API is used to create a DDoS Defender protection instance.</p><p>A protection instance is the basic unit that carries protection policies and protected resources in DDoS Defender. After creation, you can configure protection policies in the instance and bind cloud resources that need protection.</p><p><strong>Prerequisites:</strong> The current Tencent Cloud root account has subscribed to a DDoS Defender plan. For details, see <a href="https://www.tencentcloud.com/document/product/297/137989?from_cn_redirect=1">Purchase Guide</a>.</p>

        :param request: Request instance for CreateProtection.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.CreateProtectionRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.CreateProtectionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateProtection", params, headers=headers)
            response = json.loads(body)
            model = models.CreateProtectionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProtection(self, request):
        r"""<p>This API is used to delete a protection instance.</p>
        <p>After deletion, the protection instance and its bound protection policies will no longer take effect. Ensure that no protected resources are in use in the protection instance, or rebind the protected resources to another protection instance in advance.</p>

        :param request: Request instance for DeleteProtection.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DeleteProtectionRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DeleteProtectionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProtection", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProtectionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDDoSBlockRecords(self, request):
        r"""Query block unblock records and unblocking quota info.

        :param request: Request instance for DescribeDDoSBlockRecords.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DescribeDDoSBlockRecordsRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DescribeDDoSBlockRecordsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDDoSBlockRecords", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDDoSBlockRecordsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDDoSProtectionPolicy(self, request):
        r"""<p>This API is used to query the details of L3/4 DDoS protection policies under a protection instance by instance ID.</p>

        :param request: Request instance for DescribeDDoSProtectionPolicy.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DescribeDDoSProtectionPolicyRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DescribeDDoSProtectionPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDDoSProtectionPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDDoSProtectionPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProtectionResources(self, request):
        r"""<p>This API is used to query the protected resources bound to a protection instance by the protection instance ID. Pagination and filtering by resource type are supported.</p>

        :param request: Request instance for DescribeProtectionResources.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DescribeProtectionResourcesRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DescribeProtectionResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProtectionResources", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProtectionResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProtections(self, request):
        r"""<p>This API is used to query the DDoS Defender protection instances that the current account has permission to access by filter conditions, with pagination supported.</p>

        :param request: Request instance for DescribeProtections.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DescribeProtectionsRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DescribeProtectionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProtections", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProtectionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceProtections(self, request):
        r"""<p>This API is used to query the DDoS Defender protection instance currently bound to a cloud resource by the six-segment resource format.</p>

        :param request: Request instance for DescribeResourceProtections.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.DescribeResourceProtectionsRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.DescribeResourceProtectionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceProtections", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceProtectionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDDoSProtectionPolicy(self, request):
        r"""<p>This API is used to modify the L3/4 DDoS protection policy of a protection instance by the protection instance ID.</p>

        :param request: Request instance for ModifyDDoSProtectionPolicy.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.ModifyDDoSProtectionPolicyRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ModifyDDoSProtectionPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDDoSProtectionPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDDoSProtectionPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProtection(self, request):
        r"""This API is used to modify a protection instance. You can modify the name of the protection instance.

        :param request: Request instance for ModifyProtection.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.ModifyProtectionRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ModifyProtectionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProtection", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProtectionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProtectionResource(self, request):
        r"""<p>This API is used to modify the protected resources of a protection instance.</p><p>This API is used to add, replace, or remove protected resources (that is, cloud resources bound to the instance for protection) in a protection instance.</p>

        :param request: Request instance for ModifyProtectionResource.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.ModifyProtectionResourceRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.ModifyProtectionResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProtectionResource", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProtectionResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnblockResources(self, request):
        r"""Apply for unblocking resources. You can obtain the unblocking status of resources through the DescribeDDoSBlockRecords API.

        :param request: Request instance for UnblockResources.
        :type request: :class:`tencentcloud.antiddos.v20250903.models.UnblockResourcesRequest`
        :rtype: :class:`tencentcloud.antiddos.v20250903.models.UnblockResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnblockResources", params, headers=headers)
            response = json.loads(body)
            model = models.UnblockResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))