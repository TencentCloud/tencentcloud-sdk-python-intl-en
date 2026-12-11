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
from tencentcloud.thpc.v20230321 import models


class ThpcClient(AbstractClient):
    _apiVersion = '2023-03-21'
    _endpoint = 'thpc.intl.tencentcloudapi.com'
    _service = 'thpc'


    def CreateWorkspaces(self, request):
        r"""This API is used to create workspaces.

        :param request: Request instance for CreateWorkspaces.
        :type request: :class:`tencentcloud.thpc.v20230321.models.CreateWorkspacesRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.CreateWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspaces(self, request):
        r"""This API is used to query the workspace list.

        :param request: Request instance for DescribeWorkspaces.
        :type request: :class:`tencentcloud.thpc.v20230321.models.DescribeWorkspacesRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.DescribeWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InquirePriceModifyWorkspacesChargeType(self, request):
        r"""This API is used to query the price of converting pay-as-you-go workspaces to monthly subscription. It does not create orders or change resources.

        :param request: Request instance for InquirePriceModifyWorkspacesChargeType.
        :type request: :class:`tencentcloud.thpc.v20230321.models.InquirePriceModifyWorkspacesChargeTypeRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.InquirePriceModifyWorkspacesChargeTypeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InquirePriceModifyWorkspacesChargeType", params, headers=headers)
            response = json.loads(body)
            model = models.InquirePriceModifyWorkspacesChargeTypeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyWorkspacesAttribute(self, request):
        r"""This API is used to modify workspace attributes. Currently, only the workspace name can be modified.

        :param request: Request instance for ModifyWorkspacesAttribute.
        :type request: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesAttributeRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesAttributeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyWorkspacesAttribute", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyWorkspacesAttributeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyWorkspacesChargeType(self, request):
        r"""This API is used to submit an order for converting a pay-as-you-go workspace to monthly subscription. Only workspaces in the ONLINE state with the POSTPAID_BY_HOUR billing mode are supported.

        :param request: Request instance for ModifyWorkspacesChargeType.
        :type request: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesChargeTypeRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesChargeTypeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyWorkspacesChargeType", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyWorkspacesChargeTypeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyWorkspacesRenewFlag(self, request):
        r"""This API is used to modify the attributes of a workspace. Currently, only the name of a workspace can be modified.

        :param request: Request instance for ModifyWorkspacesRenewFlag.
        :type request: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesRenewFlagRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.ModifyWorkspacesRenewFlagResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyWorkspacesRenewFlag", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyWorkspacesRenewFlagResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def TerminateWorkspaces(self, request):
        r"""This API is used to actively return workspaces.

        :param request: Request instance for TerminateWorkspaces.
        :type request: :class:`tencentcloud.thpc.v20230321.models.TerminateWorkspacesRequest`
        :rtype: :class:`tencentcloud.thpc.v20230321.models.TerminateWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("TerminateWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.TerminateWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))