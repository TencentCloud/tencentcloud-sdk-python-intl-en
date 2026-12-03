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


class ActionSummaryOverviewItem(AbstractModel):
    r"""Transaction type details in the customer bill data totaled by payment mode

    """

    def __init__(self):
        r"""
        :param _ActionType: Transaction type code.
        :type ActionType: str
        :param _ActionTypeName: Transaction type name.
        :type ActionTypeName: str
        :param _OriginalCost: Actual total consumption, up to 8 decimal places.
        :type OriginalCost: str
        :param _VoucherPayAmount: Voucher payment amount, up to 8 decimal places.
        :type VoucherPayAmount: str
        :param _TotalCost: Total consumption, up to 8 decimal places.
        :type TotalCost: str
        """
        self._ActionType = None
        self._ActionTypeName = None
        self._OriginalCost = None
        self._VoucherPayAmount = None
        self._TotalCost = None

    @property
    def ActionType(self):
        r"""Transaction type code.
        :rtype: str
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType

    @property
    def ActionTypeName(self):
        r"""Transaction type name.
        :rtype: str
        """
        return self._ActionTypeName

    @ActionTypeName.setter
    def ActionTypeName(self, ActionTypeName):
        self._ActionTypeName = ActionTypeName

    @property
    def OriginalCost(self):
        r"""Actual total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def VoucherPayAmount(self):
        r"""Voucher payment amount, up to 8 decimal places.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def TotalCost(self):
        r"""Total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._ActionType = params.get("ActionType")
        self._ActionTypeName = params.get("ActionTypeName")
        self._OriginalCost = params.get("OriginalCost")
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AllocateCreditPoolRequest(AbstractModel):
    r"""AllocateCreditPool request structure.

    """

    def __init__(self):
        r"""
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _Credit: Allocated amount.
        :type Credit: float
        """
        self._SubAgentUin = None
        self._Credit = None

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def Credit(self):
        r"""Allocated amount.
        :rtype: float
        """
        return self._Credit

    @Credit.setter
    def Credit(self, Credit):
        self._Credit = Credit


    def _deserialize(self, params):
        self._SubAgentUin = params.get("SubAgentUin")
        self._Credit = params.get("Credit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AllocateCreditPoolResponse(AbstractModel):
    r"""AllocateCreditPool response structure.

    """

    def __init__(self):
        r"""
        :param _RemainingCredit: Current total remaining quota.
        :type RemainingCredit: float
        :param _TotalCredit: Total allocated quota.
        :type TotalCredit: float
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._RemainingCredit = None
        self._TotalCredit = None
        self._RequestId = None

    @property
    def RemainingCredit(self):
        r"""Current total remaining quota.
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

    @property
    def TotalCredit(self):
        r"""Total allocated quota.
        :rtype: float
        """
        return self._TotalCredit

    @TotalCredit.setter
    def TotalCredit(self, TotalCredit):
        self._TotalCredit = TotalCredit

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
        self._RemainingCredit = params.get("RemainingCredit")
        self._TotalCredit = params.get("TotalCredit")
        self._RequestId = params.get("RequestId")


class AllocateCustomerCreditRequest(AbstractModel):
    r"""AllocateCustomerCredit request structure.

    """

    def __init__(self):
        r"""
        :param _AddedCredit: Specific value of the credit allocated to the customer
        :type AddedCredit: float
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        :param _Remark: Remark
        :type Remark: str
        """
        self._AddedCredit = None
        self._ClientUin = None
        self._Remark = None

    @property
    def AddedCredit(self):
        r"""Specific value of the credit allocated to the customer
        :rtype: float
        """
        return self._AddedCredit

    @AddedCredit.setter
    def AddedCredit(self, AddedCredit):
        self._AddedCredit = AddedCredit

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Remark(self):
        r"""Remark
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark


    def _deserialize(self, params):
        self._AddedCredit = params.get("AddedCredit")
        self._ClientUin = params.get("ClientUin")
        self._Remark = params.get("Remark")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AllocateCustomerCreditResponse(AbstractModel):
    r"""AllocateCustomerCredit response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCredit: The updated total credit
        :type TotalCredit: float
        :param _RemainingCredit: The updated available credit
        :type RemainingCredit: float
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCredit = None
        self._RemainingCredit = None
        self._RequestId = None

    @property
    def TotalCredit(self):
        r"""The updated total credit
        :rtype: float
        """
        return self._TotalCredit

    @TotalCredit.setter
    def TotalCredit(self, TotalCredit):
        self._TotalCredit = TotalCredit

    @property
    def RemainingCredit(self):
        r"""The updated available credit
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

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
        self._TotalCredit = params.get("TotalCredit")
        self._RemainingCredit = params.get("RemainingCredit")
        self._RequestId = params.get("RequestId")


class ApproveClientApplyRequest(AbstractModel):
    r"""ApproveClientApply request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUin: Sub-customer uin.
        :type ClientUin: int
        :param _ApproveType: Approval type. only supports pass and reject.
        :type ApproveType: str
        :param _RejectReason: Reason for rejection. required only when approvetype is reject.
        :type RejectReason: str
        """
        self._ClientUin = None
        self._ApproveType = None
        self._RejectReason = None

    @property
    def ClientUin(self):
        r"""Sub-customer uin.
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def ApproveType(self):
        r"""Approval type. only supports pass and reject.
        :rtype: str
        """
        return self._ApproveType

    @ApproveType.setter
    def ApproveType(self, ApproveType):
        self._ApproveType = ApproveType

    @property
    def RejectReason(self):
        r"""Reason for rejection. required only when approvetype is reject.
        :rtype: str
        """
        return self._RejectReason

    @RejectReason.setter
    def RejectReason(self, RejectReason):
        self._RejectReason = RejectReason


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._ApproveType = params.get("ApproveType")
        self._RejectReason = params.get("RejectReason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApproveClientApplyResponse(AbstractModel):
    r"""ApproveClientApply response structure.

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


class ApproveSubAgentApplyRequest(AbstractModel):
    r"""ApproveSubAgentApply request structure.

    """

    def __init__(self):
        r"""
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _ApproveType: Approval type. Only pass and reject are supported.
        :type ApproveType: str
        :param _RejectReason: Reason for rejection. Fill in only when ApproveType is reject.
        :type RejectReason: str
        """
        self._SubAgentUin = None
        self._ApproveType = None
        self._RejectReason = None

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def ApproveType(self):
        r"""Approval type. Only pass and reject are supported.
        :rtype: str
        """
        return self._ApproveType

    @ApproveType.setter
    def ApproveType(self, ApproveType):
        self._ApproveType = ApproveType

    @property
    def RejectReason(self):
        r"""Reason for rejection. Fill in only when ApproveType is reject.
        :rtype: str
        """
        return self._RejectReason

    @RejectReason.setter
    def RejectReason(self, RejectReason):
        self._RejectReason = RejectReason


    def _deserialize(self, params):
        self._SubAgentUin = params.get("SubAgentUin")
        self._ApproveType = params.get("ApproveType")
        self._RejectReason = params.get("RejectReason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ApproveSubAgentApplyResponse(AbstractModel):
    r"""ApproveSubAgentApply response structure.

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


class BillDetailData(AbstractModel):
    r"""Customer Bill Details

    """

    def __init__(self):
        r"""
        :param _PayerAccountId: <p> Distributor account</p>
        :type PayerAccountId: int
        :param _OwnerAccountId: <p>Sub-Customer account</p>
        :type OwnerAccountId: int
        :param _OperatorAccountId: <p>Operator account</p>
        :type OperatorAccountId: int
        :param _ProductName: <p>Product name.</p>
        :type ProductName: str
        :param _BillingMode: <p>Billing mode</p><p>Enumeration values:</p><ul><li>yearly/monthly subscription</li><li>Pay-As-You-Go resources</li></ul>
        :type BillingMode: str
        :param _ProjectName: <p>Project name.</p>
        :type ProjectName: str
        :param _Region: <p>Associated region of the resource</p>
        :type Region: str
        :param _AvailabilityZone: <p>Availability zone of resource</p>
        :type AvailabilityZone: str
        :param _InstanceId: <p>Instance ID.</p>
        :type InstanceId: str
        :param _InstanceName: <p>Instance name.</p>
        :type InstanceName: str
        :param _SubProductName: <p>Sub-product name</p>
        :type SubProductName: str
        :param _TransactionType: <p>Settlement type</p>
        :type TransactionType: str
        :param _TransactionId: <p>Transaction log ID</p>
        :type TransactionId: str
        :param _TransactionTime: <p>Time of settlement</p>
        :type TransactionTime: str
        :param _UsageStartTime: <p>Resource usage start time</p>
        :type UsageStartTime: str
        :param _UsageEndTime: <p>Resource usage end time</p>
        :type UsageEndTime: str
        :param _ComponentType: <p>Component</p>
        :type ComponentType: str
        :param _ComponentName: <p>Component name</p>
        :type ComponentName: str
        :param _ComponentListPrice: <p>Component list price</p>
        :type ComponentListPrice: str
        :param _ComponentPriceMeasurementUnit: <p>Price unit</p>
        :type ComponentPriceMeasurementUnit: str
        :param _ComponentUsage: <p>Component usage</p>
        :type ComponentUsage: str
        :param _ComponentUsageUnit: <p>Component usage unit</p>
        :type ComponentUsageUnit: str
        :param _UsageDuration: <p>Resource usage duration</p>
        :type UsageDuration: str
        :param _DurationUnit: <p>Duration unit</p>
        :type DurationUnit: str
        :param _OriginalCost: <p>Original total price<br>Original Cost = Component List Price * Component Usage * Usage Duration</p>
        :type OriginalCost: str
        :param _DiscountRate: <p>Discount (default: 1) - abandoned</p>
        :type DiscountRate: str
        :param _Currency: <p>Currency.</p>
        :type Currency: str
        :param _TotalAmountAfterDiscount: <p>Total cost after discount</p>
        :type TotalAmountAfterDiscount: str
        :param _VoucherDeduction: <p>Voucher deducted amount</p>
        :type VoucherDeduction: str
        :param _TotalCost: <p>= Total Amount After Discount - Voucher Deduction</p>
        :type TotalCost: str
        :param _Id: <p>id</p>
        :type Id: str
        :param _CustomerDiscountRate: <p>customer discount rate. The discount rate for customers of resellers, set by the reseller. The default value is 1.</p>
        :type CustomerDiscountRate: str
        :param _BusinessCode: <p>Product code</p>
        :type BusinessCode: str
        :param _ProductCode: <p>Sub-product code</p>
        :type ProductCode: str
        :param _ComponentCode: <p>Component type code</p>
        :type ComponentCode: str
        :param _ItemCode: <p>Component code</p>
        :type ItemCode: str
        """
        self._PayerAccountId = None
        self._OwnerAccountId = None
        self._OperatorAccountId = None
        self._ProductName = None
        self._BillingMode = None
        self._ProjectName = None
        self._Region = None
        self._AvailabilityZone = None
        self._InstanceId = None
        self._InstanceName = None
        self._SubProductName = None
        self._TransactionType = None
        self._TransactionId = None
        self._TransactionTime = None
        self._UsageStartTime = None
        self._UsageEndTime = None
        self._ComponentType = None
        self._ComponentName = None
        self._ComponentListPrice = None
        self._ComponentPriceMeasurementUnit = None
        self._ComponentUsage = None
        self._ComponentUsageUnit = None
        self._UsageDuration = None
        self._DurationUnit = None
        self._OriginalCost = None
        self._DiscountRate = None
        self._Currency = None
        self._TotalAmountAfterDiscount = None
        self._VoucherDeduction = None
        self._TotalCost = None
        self._Id = None
        self._CustomerDiscountRate = None
        self._BusinessCode = None
        self._ProductCode = None
        self._ComponentCode = None
        self._ItemCode = None

    @property
    def PayerAccountId(self):
        r"""<p> Distributor account</p>
        :rtype: int
        """
        return self._PayerAccountId

    @PayerAccountId.setter
    def PayerAccountId(self, PayerAccountId):
        self._PayerAccountId = PayerAccountId

    @property
    def OwnerAccountId(self):
        r"""<p>Sub-Customer account</p>
        :rtype: int
        """
        return self._OwnerAccountId

    @OwnerAccountId.setter
    def OwnerAccountId(self, OwnerAccountId):
        self._OwnerAccountId = OwnerAccountId

    @property
    def OperatorAccountId(self):
        r"""<p>Operator account</p>
        :rtype: int
        """
        return self._OperatorAccountId

    @OperatorAccountId.setter
    def OperatorAccountId(self, OperatorAccountId):
        self._OperatorAccountId = OperatorAccountId

    @property
    def ProductName(self):
        r"""<p>Product name.</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def BillingMode(self):
        r"""<p>Billing mode</p><p>Enumeration values:</p><ul><li>yearly/monthly subscription</li><li>Pay-As-You-Go resources</li></ul>
        :rtype: str
        """
        return self._BillingMode

    @BillingMode.setter
    def BillingMode(self, BillingMode):
        self._BillingMode = BillingMode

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
    def Region(self):
        r"""<p>Associated region of the resource</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AvailabilityZone(self):
        r"""<p>Availability zone of resource</p>
        :rtype: str
        """
        return self._AvailabilityZone

    @AvailabilityZone.setter
    def AvailabilityZone(self, AvailabilityZone):
        self._AvailabilityZone = AvailabilityZone

    @property
    def InstanceId(self):
        r"""<p>Instance ID.</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>Instance name.</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def SubProductName(self):
        r"""<p>Sub-product name</p>
        :rtype: str
        """
        return self._SubProductName

    @SubProductName.setter
    def SubProductName(self, SubProductName):
        self._SubProductName = SubProductName

    @property
    def TransactionType(self):
        r"""<p>Settlement type</p>
        :rtype: str
        """
        return self._TransactionType

    @TransactionType.setter
    def TransactionType(self, TransactionType):
        self._TransactionType = TransactionType

    @property
    def TransactionId(self):
        r"""<p>Transaction log ID</p>
        :rtype: str
        """
        return self._TransactionId

    @TransactionId.setter
    def TransactionId(self, TransactionId):
        self._TransactionId = TransactionId

    @property
    def TransactionTime(self):
        r"""<p>Time of settlement</p>
        :rtype: str
        """
        return self._TransactionTime

    @TransactionTime.setter
    def TransactionTime(self, TransactionTime):
        self._TransactionTime = TransactionTime

    @property
    def UsageStartTime(self):
        r"""<p>Resource usage start time</p>
        :rtype: str
        """
        return self._UsageStartTime

    @UsageStartTime.setter
    def UsageStartTime(self, UsageStartTime):
        self._UsageStartTime = UsageStartTime

    @property
    def UsageEndTime(self):
        r"""<p>Resource usage end time</p>
        :rtype: str
        """
        return self._UsageEndTime

    @UsageEndTime.setter
    def UsageEndTime(self, UsageEndTime):
        self._UsageEndTime = UsageEndTime

    @property
    def ComponentType(self):
        r"""<p>Component</p>
        :rtype: str
        """
        return self._ComponentType

    @ComponentType.setter
    def ComponentType(self, ComponentType):
        self._ComponentType = ComponentType

    @property
    def ComponentName(self):
        r"""<p>Component name</p>
        :rtype: str
        """
        return self._ComponentName

    @ComponentName.setter
    def ComponentName(self, ComponentName):
        self._ComponentName = ComponentName

    @property
    def ComponentListPrice(self):
        r"""<p>Component list price</p>
        :rtype: str
        """
        return self._ComponentListPrice

    @ComponentListPrice.setter
    def ComponentListPrice(self, ComponentListPrice):
        self._ComponentListPrice = ComponentListPrice

    @property
    def ComponentPriceMeasurementUnit(self):
        r"""<p>Price unit</p>
        :rtype: str
        """
        return self._ComponentPriceMeasurementUnit

    @ComponentPriceMeasurementUnit.setter
    def ComponentPriceMeasurementUnit(self, ComponentPriceMeasurementUnit):
        self._ComponentPriceMeasurementUnit = ComponentPriceMeasurementUnit

    @property
    def ComponentUsage(self):
        r"""<p>Component usage</p>
        :rtype: str
        """
        return self._ComponentUsage

    @ComponentUsage.setter
    def ComponentUsage(self, ComponentUsage):
        self._ComponentUsage = ComponentUsage

    @property
    def ComponentUsageUnit(self):
        r"""<p>Component usage unit</p>
        :rtype: str
        """
        return self._ComponentUsageUnit

    @ComponentUsageUnit.setter
    def ComponentUsageUnit(self, ComponentUsageUnit):
        self._ComponentUsageUnit = ComponentUsageUnit

    @property
    def UsageDuration(self):
        r"""<p>Resource usage duration</p>
        :rtype: str
        """
        return self._UsageDuration

    @UsageDuration.setter
    def UsageDuration(self, UsageDuration):
        self._UsageDuration = UsageDuration

    @property
    def DurationUnit(self):
        r"""<p>Duration unit</p>
        :rtype: str
        """
        return self._DurationUnit

    @DurationUnit.setter
    def DurationUnit(self, DurationUnit):
        self._DurationUnit = DurationUnit

    @property
    def OriginalCost(self):
        r"""<p>Original total price<br>Original Cost = Component List Price * Component Usage * Usage Duration</p>
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def DiscountRate(self):
        r"""<p>Discount (default: 1) - abandoned</p>
        :rtype: str
        """
        return self._DiscountRate

    @DiscountRate.setter
    def DiscountRate(self, DiscountRate):
        self._DiscountRate = DiscountRate

    @property
    def Currency(self):
        r"""<p>Currency.</p>
        :rtype: str
        """
        return self._Currency

    @Currency.setter
    def Currency(self, Currency):
        self._Currency = Currency

    @property
    def TotalAmountAfterDiscount(self):
        r"""<p>Total cost after discount</p>
        :rtype: str
        """
        return self._TotalAmountAfterDiscount

    @TotalAmountAfterDiscount.setter
    def TotalAmountAfterDiscount(self, TotalAmountAfterDiscount):
        self._TotalAmountAfterDiscount = TotalAmountAfterDiscount

    @property
    def VoucherDeduction(self):
        r"""<p>Voucher deducted amount</p>
        :rtype: str
        """
        return self._VoucherDeduction

    @VoucherDeduction.setter
    def VoucherDeduction(self, VoucherDeduction):
        self._VoucherDeduction = VoucherDeduction

    @property
    def TotalCost(self):
        r"""<p>= Total Amount After Discount - Voucher Deduction</p>
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost

    @property
    def Id(self):
        r"""<p>id</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def CustomerDiscountRate(self):
        r"""<p>customer discount rate. The discount rate for customers of resellers, set by the reseller. The default value is 1.</p>
        :rtype: str
        """
        return self._CustomerDiscountRate

    @CustomerDiscountRate.setter
    def CustomerDiscountRate(self, CustomerDiscountRate):
        self._CustomerDiscountRate = CustomerDiscountRate

    @property
    def BusinessCode(self):
        r"""<p>Product code</p>
        :rtype: str
        """
        return self._BusinessCode

    @BusinessCode.setter
    def BusinessCode(self, BusinessCode):
        self._BusinessCode = BusinessCode

    @property
    def ProductCode(self):
        r"""<p>Sub-product code</p>
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def ComponentCode(self):
        r"""<p>Component type code</p>
        :rtype: str
        """
        return self._ComponentCode

    @ComponentCode.setter
    def ComponentCode(self, ComponentCode):
        self._ComponentCode = ComponentCode

    @property
    def ItemCode(self):
        r"""<p>Component code</p>
        :rtype: str
        """
        return self._ItemCode

    @ItemCode.setter
    def ItemCode(self, ItemCode):
        self._ItemCode = ItemCode


    def _deserialize(self, params):
        self._PayerAccountId = params.get("PayerAccountId")
        self._OwnerAccountId = params.get("OwnerAccountId")
        self._OperatorAccountId = params.get("OperatorAccountId")
        self._ProductName = params.get("ProductName")
        self._BillingMode = params.get("BillingMode")
        self._ProjectName = params.get("ProjectName")
        self._Region = params.get("Region")
        self._AvailabilityZone = params.get("AvailabilityZone")
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._SubProductName = params.get("SubProductName")
        self._TransactionType = params.get("TransactionType")
        self._TransactionId = params.get("TransactionId")
        self._TransactionTime = params.get("TransactionTime")
        self._UsageStartTime = params.get("UsageStartTime")
        self._UsageEndTime = params.get("UsageEndTime")
        self._ComponentType = params.get("ComponentType")
        self._ComponentName = params.get("ComponentName")
        self._ComponentListPrice = params.get("ComponentListPrice")
        self._ComponentPriceMeasurementUnit = params.get("ComponentPriceMeasurementUnit")
        self._ComponentUsage = params.get("ComponentUsage")
        self._ComponentUsageUnit = params.get("ComponentUsageUnit")
        self._UsageDuration = params.get("UsageDuration")
        self._DurationUnit = params.get("DurationUnit")
        self._OriginalCost = params.get("OriginalCost")
        self._DiscountRate = params.get("DiscountRate")
        self._Currency = params.get("Currency")
        self._TotalAmountAfterDiscount = params.get("TotalAmountAfterDiscount")
        self._VoucherDeduction = params.get("VoucherDeduction")
        self._TotalCost = params.get("TotalCost")
        self._Id = params.get("Id")
        self._CustomerDiscountRate = params.get("CustomerDiscountRate")
        self._BusinessCode = params.get("BusinessCode")
        self._ProductCode = params.get("ProductCode")
        self._ComponentCode = params.get("ComponentCode")
        self._ItemCode = params.get("ItemCode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BillQueryFilterMsg(AbstractModel):
    r"""Query condition content kv format for bills

    """

    def __init__(self):
        r"""
        :param _Key: <p>Query condition key: various codes</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Key: str
        :param _Value: <p>Query condition value: Display name</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>Query condition key: various codes</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>Query condition value: Display name</p>
Note: This field may return null, indicating that no valid values can be obtained.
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
        


class BusinessInfo(AbstractModel):
    r"""Product information

    """

    def __init__(self):
        r"""
        :param _BusinessCodeName: Product name.
        :type BusinessCodeName: str
        :param _BusinessCode: Product code.
        :type BusinessCode: str
        :param _OriginalCost: Original price.
        :type OriginalCost: str
        :param _VoucherPayAmount: Voucher amount.
        :type VoucherPayAmount: str
        :param _RICost: RI deduction.
        :type RICost: str
        :param _TotalCost: Total amount.
        :type TotalCost: str
        """
        self._BusinessCodeName = None
        self._BusinessCode = None
        self._OriginalCost = None
        self._VoucherPayAmount = None
        self._RICost = None
        self._TotalCost = None

    @property
    def BusinessCodeName(self):
        r"""Product name.
        :rtype: str
        """
        return self._BusinessCodeName

    @BusinessCodeName.setter
    def BusinessCodeName(self, BusinessCodeName):
        self._BusinessCodeName = BusinessCodeName

    @property
    def BusinessCode(self):
        r"""Product code.
        :rtype: str
        """
        return self._BusinessCode

    @BusinessCode.setter
    def BusinessCode(self, BusinessCode):
        self._BusinessCode = BusinessCode

    @property
    def OriginalCost(self):
        r"""Original price.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def VoucherPayAmount(self):
        r"""Voucher amount.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def RICost(self):
        r"""RI deduction.
        :rtype: str
        """
        return self._RICost

    @RICost.setter
    def RICost(self, RICost):
        self._RICost = RICost

    @property
    def TotalCost(self):
        r"""Total amount.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._BusinessCodeName = params.get("BusinessCodeName")
        self._BusinessCode = params.get("BusinessCode")
        self._OriginalCost = params.get("OriginalCost")
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._RICost = params.get("RICost")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BusinessSummaryOverviewItem(AbstractModel):
    r"""Product details in the customer bill data totaled by product

    """

    def __init__(self):
        r"""
        :param _BusinessCode: Product code.
        :type BusinessCode: str
        :param _BusinessCodeName: Product name.
        :type BusinessCodeName: str
        :param _OriginalCost: List price, keep 8 decimal places.
        :type OriginalCost: str
        :param _VoucherPayAmount: Voucher payment amount, keep 8 decimal places.
        :type VoucherPayAmount: str
        :param _TotalCost: Consumption amount, keep 8 decimal places.
        :type TotalCost: str
        """
        self._BusinessCode = None
        self._BusinessCodeName = None
        self._OriginalCost = None
        self._VoucherPayAmount = None
        self._TotalCost = None

    @property
    def BusinessCode(self):
        r"""Product code.
        :rtype: str
        """
        return self._BusinessCode

    @BusinessCode.setter
    def BusinessCode(self, BusinessCode):
        self._BusinessCode = BusinessCode

    @property
    def BusinessCodeName(self):
        r"""Product name.
        :rtype: str
        """
        return self._BusinessCodeName

    @BusinessCodeName.setter
    def BusinessCodeName(self, BusinessCodeName):
        self._BusinessCodeName = BusinessCodeName

    @property
    def OriginalCost(self):
        r"""List price, keep 8 decimal places.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def VoucherPayAmount(self):
        r"""Voucher payment amount, keep 8 decimal places.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def TotalCost(self):
        r"""Consumption amount, keep 8 decimal places.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._BusinessCode = params.get("BusinessCode")
        self._BusinessCodeName = params.get("BusinessCodeName")
        self._OriginalCost = params.get("OriginalCost")
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CostAnalyzeDimensionData(AbstractModel):
    r"""Cost analysis dimension data

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>Total number of entries by dimension statistics</p>
        :type TotalCount: int
        :param _SumCost: <p>Sum value</p>
        :type SumCost: str
        :param _PeriodItemDetail: <p>Total amount by date dimension</p>
        :type PeriodItemDetail: list of PeriodItemDetail
        """
        self._TotalCount = None
        self._SumCost = None
        self._PeriodItemDetail = None

    @property
    def TotalCount(self):
        r"""<p>Total number of entries by dimension statistics</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SumCost(self):
        r"""<p>Sum value</p>
        :rtype: str
        """
        return self._SumCost

    @SumCost.setter
    def SumCost(self, SumCost):
        self._SumCost = SumCost

    @property
    def PeriodItemDetail(self):
        r"""<p>Total amount by date dimension</p>
        :rtype: list of PeriodItemDetail
        """
        return self._PeriodItemDetail

    @PeriodItemDetail.setter
    def PeriodItemDetail(self, PeriodItemDetail):
        self._PeriodItemDetail = PeriodItemDetail


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._SumCost = params.get("SumCost")
        if params.get("PeriodItemDetail") is not None:
            self._PeriodItemDetail = []
            for item in params.get("PeriodItemDetail"):
                obj = PeriodItemDetail()
                obj._deserialize(item)
                self._PeriodItemDetail.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CostAnalyzeFilter(AbstractModel):
    r"""Cost analysis filter input

    """

    def __init__(self):
        r"""
        :param _BusinessIn: <p>Contains product code</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type BusinessIn: list of str
        :param _ProductIn: <p>Contains sub-product code</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type ProductIn: list of str
        :param _RegionIn: <p>Contains region id</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type RegionIn: list of str
        :param _ActionTypeIn: <p>Contains transaction type</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type ActionTypeIn: list of str
        :param _PayModeIn: <p>Includes payment mode</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type PayModeIn: list of str
        :param _ProjectIn: <p>Include project name</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type ProjectIn: list of str
        :param _PayerUinIn: <p>Contains payer uin</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type PayerUinIn: list of str
        :param _TagKey: <p>Tag key.</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type TagKey: str
        :param _TagIn: <p>Tag value list</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type TagIn: list of str
        :param _ZoneIn: <p>Contains availability zones</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type ZoneIn: list of str
        :param _OwnerUinIn: <p>Owner uin</p>
        :type OwnerUinIn: list of str
        :param _ComponentIn: <p>Component type info</p>
        :type ComponentIn: list of str
        :param _ItemIn: <p>Component name</p>
        :type ItemIn: list of str
        :param _ResourceIn: <p>Resource id information</p>
        :type ResourceIn: list of str
        """
        self._BusinessIn = None
        self._ProductIn = None
        self._RegionIn = None
        self._ActionTypeIn = None
        self._PayModeIn = None
        self._ProjectIn = None
        self._PayerUinIn = None
        self._TagKey = None
        self._TagIn = None
        self._ZoneIn = None
        self._OwnerUinIn = None
        self._ComponentIn = None
        self._ItemIn = None
        self._ResourceIn = None

    @property
    def BusinessIn(self):
        r"""<p>Contains product code</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._BusinessIn

    @BusinessIn.setter
    def BusinessIn(self, BusinessIn):
        self._BusinessIn = BusinessIn

    @property
    def ProductIn(self):
        r"""<p>Contains sub-product code</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._ProductIn

    @ProductIn.setter
    def ProductIn(self, ProductIn):
        self._ProductIn = ProductIn

    @property
    def RegionIn(self):
        r"""<p>Contains region id</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._RegionIn

    @RegionIn.setter
    def RegionIn(self, RegionIn):
        self._RegionIn = RegionIn

    @property
    def ActionTypeIn(self):
        r"""<p>Contains transaction type</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._ActionTypeIn

    @ActionTypeIn.setter
    def ActionTypeIn(self, ActionTypeIn):
        self._ActionTypeIn = ActionTypeIn

    @property
    def PayModeIn(self):
        r"""<p>Includes payment mode</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._PayModeIn

    @PayModeIn.setter
    def PayModeIn(self, PayModeIn):
        self._PayModeIn = PayModeIn

    @property
    def ProjectIn(self):
        r"""<p>Include project name</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._ProjectIn

    @ProjectIn.setter
    def ProjectIn(self, ProjectIn):
        self._ProjectIn = ProjectIn

    @property
    def PayerUinIn(self):
        r"""<p>Contains payer uin</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._PayerUinIn

    @PayerUinIn.setter
    def PayerUinIn(self, PayerUinIn):
        self._PayerUinIn = PayerUinIn

    @property
    def TagKey(self):
        r"""<p>Tag key.</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagIn(self):
        r"""<p>Tag value list</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._TagIn

    @TagIn.setter
    def TagIn(self, TagIn):
        self._TagIn = TagIn

    @property
    def ZoneIn(self):
        r"""<p>Contains availability zones</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of str
        """
        return self._ZoneIn

    @ZoneIn.setter
    def ZoneIn(self, ZoneIn):
        self._ZoneIn = ZoneIn

    @property
    def OwnerUinIn(self):
        r"""<p>Owner uin</p>
        :rtype: list of str
        """
        return self._OwnerUinIn

    @OwnerUinIn.setter
    def OwnerUinIn(self, OwnerUinIn):
        self._OwnerUinIn = OwnerUinIn

    @property
    def ComponentIn(self):
        r"""<p>Component type info</p>
        :rtype: list of str
        """
        return self._ComponentIn

    @ComponentIn.setter
    def ComponentIn(self, ComponentIn):
        self._ComponentIn = ComponentIn

    @property
    def ItemIn(self):
        r"""<p>Component name</p>
        :rtype: list of str
        """
        return self._ItemIn

    @ItemIn.setter
    def ItemIn(self, ItemIn):
        self._ItemIn = ItemIn

    @property
    def ResourceIn(self):
        r"""<p>Resource id information</p>
        :rtype: list of str
        """
        return self._ResourceIn

    @ResourceIn.setter
    def ResourceIn(self, ResourceIn):
        self._ResourceIn = ResourceIn


    def _deserialize(self, params):
        self._BusinessIn = params.get("BusinessIn")
        self._ProductIn = params.get("ProductIn")
        self._RegionIn = params.get("RegionIn")
        self._ActionTypeIn = params.get("ActionTypeIn")
        self._PayModeIn = params.get("PayModeIn")
        self._ProjectIn = params.get("ProjectIn")
        self._PayerUinIn = params.get("PayerUinIn")
        self._TagKey = params.get("TagKey")
        self._TagIn = params.get("TagIn")
        self._ZoneIn = params.get("ZoneIn")
        self._OwnerUinIn = params.get("OwnerUinIn")
        self._ComponentIn = params.get("ComponentIn")
        self._ItemIn = params.get("ItemIn")
        self._ResourceIn = params.get("ResourceIn")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CostAnalyzeFilterDetail(AbstractModel):
    r"""Advanced filtering for cost analysis

    """

    def __init__(self):
        r"""
        :param _Business: <p>Product key-value pair.</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Business: list of BillQueryFilterMsg
        :param _Region: <p>Region key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Region: list of BillQueryFilterMsg
        :param _Zone: <p>Availability zone key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Zone: list of BillQueryFilterMsg
        :param _ActionType: <p>Transaction type key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type ActionType: list of BillQueryFilterMsg
        :param _PayMode: <p>Key-value pair of payment mode</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type PayMode: list of BillQueryFilterMsg
        :param _Project: <p>Project key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type Project: list of BillQueryFilterMsg
        :param _PayerUin: <p>Payer uin information</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :type PayerUin: list of BillQueryFilterMsg
        :param _OwnerUin: <p>Sub-account uin information</p>
        :type OwnerUin: list of BillQueryFilterMsg
        """
        self._Business = None
        self._Region = None
        self._Zone = None
        self._ActionType = None
        self._PayMode = None
        self._Project = None
        self._PayerUin = None
        self._OwnerUin = None

    @property
    def Business(self):
        r"""<p>Product key-value pair.</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._Business

    @Business.setter
    def Business(self, Business):
        self._Business = Business

    @property
    def Region(self):
        r"""<p>Region key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""<p>Availability zone key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def ActionType(self):
        r"""<p>Transaction type key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType

    @property
    def PayMode(self):
        r"""<p>Key-value pair of payment mode</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def Project(self):
        r"""<p>Project key-value pair</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._Project

    @Project.setter
    def Project(self, Project):
        self._Project = Project

    @property
    def PayerUin(self):
        r"""<p>Payer uin information</p>
Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of BillQueryFilterMsg
        """
        return self._PayerUin

    @PayerUin.setter
    def PayerUin(self, PayerUin):
        self._PayerUin = PayerUin

    @property
    def OwnerUin(self):
        r"""<p>Sub-account uin information</p>
        :rtype: list of BillQueryFilterMsg
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        if params.get("Business") is not None:
            self._Business = []
            for item in params.get("Business"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._Business.append(obj)
        if params.get("Region") is not None:
            self._Region = []
            for item in params.get("Region"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._Region.append(obj)
        if params.get("Zone") is not None:
            self._Zone = []
            for item in params.get("Zone"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._Zone.append(obj)
        if params.get("ActionType") is not None:
            self._ActionType = []
            for item in params.get("ActionType"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._ActionType.append(obj)
        if params.get("PayMode") is not None:
            self._PayMode = []
            for item in params.get("PayMode"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._PayMode.append(obj)
        if params.get("Project") is not None:
            self._Project = []
            for item in params.get("Project"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._Project.append(obj)
        if params.get("PayerUin") is not None:
            self._PayerUin = []
            for item in params.get("PayerUin"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._PayerUin.append(obj)
        if params.get("OwnerUin") is not None:
            self._OwnerUin = []
            for item in params.get("OwnerUin"):
                obj = BillQueryFilterMsg()
                obj._deserialize(item)
                self._OwnerUin.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CountryCodeItem(AbstractModel):
    r"""Element type of the `GetCountryCodes` API

    """

    def __init__(self):
        r"""
        :param _EnName: Country/region name in English
        :type EnName: str
        :param _Name: Country/region name in Chinese
        :type Name: str
        :param _IOS2: ISO2 standard country/region code
        :type IOS2: str
        :param _IOS3: ISO3 standard country/region code
        :type IOS3: str
        :param _Code: International dialing code
        :type Code: str
        """
        self._EnName = None
        self._Name = None
        self._IOS2 = None
        self._IOS3 = None
        self._Code = None

    @property
    def EnName(self):
        r"""Country/region name in English
        :rtype: str
        """
        return self._EnName

    @EnName.setter
    def EnName(self, EnName):
        self._EnName = EnName

    @property
    def Name(self):
        r"""Country/region name in Chinese
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def IOS2(self):
        r"""ISO2 standard country/region code
        :rtype: str
        """
        return self._IOS2

    @IOS2.setter
    def IOS2(self, IOS2):
        self._IOS2 = IOS2

    @property
    def IOS3(self):
        r"""ISO3 standard country/region code
        :rtype: str
        """
        return self._IOS3

    @IOS3.setter
    def IOS3(self, IOS3):
        self._IOS3 = IOS3

    @property
    def Code(self):
        r"""International dialing code
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code


    def _deserialize(self, params):
        self._EnName = params.get("EnName")
        self._Name = params.get("Name")
        self._IOS2 = params.get("IOS2")
        self._IOS3 = params.get("IOS3")
        self._Code = params.get("Code")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAccountRequest(AbstractModel):
    r"""CreateAccount request structure.

    """

    def __init__(self):
        r"""
        :param _AccountType: Account type of a new customer.
Valid values: `personal`, `company`.
        :type AccountType: str
        :param _Mail: Registered email address, which should be valid and correct.
such as "account@qq.com"
        :type Mail: str
        :param _Password: Account password.
Length limit: 8-20 characters
A password must contain numbers, letters, and symbols (!@#$%^&*()). Space is not allowed.
        :type Password: str
        :param _ConfirmPassword: The confirmed password, which must be the same as that entered in the `Password` field.
        :type ConfirmPassword: str
        :param _PhoneNum: Customer's mobile number.
The caller needs to ensure the validity and correctness of the mobile number. A global mobile number within a range of 1-32 digits is allowed.
The system will perform binding limit verification of the mobile number you provide, allowing a maximum of 5 accounts per mobile number.
        :type PhoneNum: str
        :param _CountryCode: Customer's country/region code, which can be obtained via the  [GetCountryCodes API](https://www.tencentcloud.com/document/product/1085/51416), such as "852".
Parameter value is not allowed to be 7,380,86.
        :type CountryCode: str
        :param _Area: Customer's ISO2 standard country/region code, which can be obtained via the [GetCountryCodes API](https://www.tencentcloud.com/document/product/1085/51416). It should correspond to the `CountryCode` field, such as `HK`.
        :type Area: str
        :param _VerifyCode: VerifyCode. This parameter is required. 
Use the [SendVerifyCode API](https://www.tencentcloud.com/document/product/1085/65907) to obtain the verifycode.The SendVerifyCode API sends a 6-digit verifycode to your specified mobile number via SMS. After receiving it, you need to pass it along with other parameters.
        :type VerifyCode: str
        :param _TradeOne: Layer-1 industry id. This is a required item and can be obtained via the [ GetTradeConfigList  API](https://www.tencentcloud.com/zh/document/product/1085/68181),
such as "kghy_01".
        :type TradeOne: str
        :param _TradeTwo: Layer-2 industry id. This is a required item and can be obtained via the [ GetTradeConfigList API](https://www.tencentcloud.com/zh/document/product/1085/68181),
such as "kghy_0101"
        :type TradeTwo: str
        :param _Extended: Extension field, which is left empty by default.
        :type Extended: str
        :param _CustomerName: For individual customers, fill in the name. for corporate customers, fill in the full company name.Constraints:
1. Length: 2~200 characters
2. Customer name cannot be pure numbers
        :type CustomerName: str
        """
        self._AccountType = None
        self._Mail = None
        self._Password = None
        self._ConfirmPassword = None
        self._PhoneNum = None
        self._CountryCode = None
        self._Area = None
        self._VerifyCode = None
        self._TradeOne = None
        self._TradeTwo = None
        self._Extended = None
        self._CustomerName = None

    @property
    def AccountType(self):
        r"""Account type of a new customer.
Valid values: `personal`, `company`.
        :rtype: str
        """
        return self._AccountType

    @AccountType.setter
    def AccountType(self, AccountType):
        self._AccountType = AccountType

    @property
    def Mail(self):
        r"""Registered email address, which should be valid and correct.
such as "account@qq.com"
        :rtype: str
        """
        return self._Mail

    @Mail.setter
    def Mail(self, Mail):
        self._Mail = Mail

    @property
    def Password(self):
        r"""Account password.
Length limit: 8-20 characters
A password must contain numbers, letters, and symbols (!@#$%^&*()). Space is not allowed.
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def ConfirmPassword(self):
        r"""The confirmed password, which must be the same as that entered in the `Password` field.
        :rtype: str
        """
        return self._ConfirmPassword

    @ConfirmPassword.setter
    def ConfirmPassword(self, ConfirmPassword):
        self._ConfirmPassword = ConfirmPassword

    @property
    def PhoneNum(self):
        r"""Customer's mobile number.
The caller needs to ensure the validity and correctness of the mobile number. A global mobile number within a range of 1-32 digits is allowed.
The system will perform binding limit verification of the mobile number you provide, allowing a maximum of 5 accounts per mobile number.
        :rtype: str
        """
        return self._PhoneNum

    @PhoneNum.setter
    def PhoneNum(self, PhoneNum):
        self._PhoneNum = PhoneNum

    @property
    def CountryCode(self):
        r"""Customer's country/region code, which can be obtained via the  [GetCountryCodes API](https://www.tencentcloud.com/document/product/1085/51416), such as "852".
Parameter value is not allowed to be 7,380,86.
        :rtype: str
        """
        return self._CountryCode

    @CountryCode.setter
    def CountryCode(self, CountryCode):
        self._CountryCode = CountryCode

    @property
    def Area(self):
        r"""Customer's ISO2 standard country/region code, which can be obtained via the [GetCountryCodes API](https://www.tencentcloud.com/document/product/1085/51416). It should correspond to the `CountryCode` field, such as `HK`.
        :rtype: str
        """
        return self._Area

    @Area.setter
    def Area(self, Area):
        self._Area = Area

    @property
    def VerifyCode(self):
        r"""VerifyCode. This parameter is required. 
Use the [SendVerifyCode API](https://www.tencentcloud.com/document/product/1085/65907) to obtain the verifycode.The SendVerifyCode API sends a 6-digit verifycode to your specified mobile number via SMS. After receiving it, you need to pass it along with other parameters.
        :rtype: str
        """
        return self._VerifyCode

    @VerifyCode.setter
    def VerifyCode(self, VerifyCode):
        self._VerifyCode = VerifyCode

    @property
    def TradeOne(self):
        r"""Layer-1 industry id. This is a required item and can be obtained via the [ GetTradeConfigList  API](https://www.tencentcloud.com/zh/document/product/1085/68181),
such as "kghy_01".
        :rtype: str
        """
        return self._TradeOne

    @TradeOne.setter
    def TradeOne(self, TradeOne):
        self._TradeOne = TradeOne

    @property
    def TradeTwo(self):
        r"""Layer-2 industry id. This is a required item and can be obtained via the [ GetTradeConfigList API](https://www.tencentcloud.com/zh/document/product/1085/68181),
such as "kghy_0101"
        :rtype: str
        """
        return self._TradeTwo

    @TradeTwo.setter
    def TradeTwo(self, TradeTwo):
        self._TradeTwo = TradeTwo

    @property
    def Extended(self):
        r"""Extension field, which is left empty by default.
        :rtype: str
        """
        return self._Extended

    @Extended.setter
    def Extended(self, Extended):
        self._Extended = Extended

    @property
    def CustomerName(self):
        r"""For individual customers, fill in the name. for corporate customers, fill in the full company name.Constraints:
1. Length: 2~200 characters
2. Customer name cannot be pure numbers
        :rtype: str
        """
        return self._CustomerName

    @CustomerName.setter
    def CustomerName(self, CustomerName):
        self._CustomerName = CustomerName


    def _deserialize(self, params):
        self._AccountType = params.get("AccountType")
        self._Mail = params.get("Mail")
        self._Password = params.get("Password")
        self._ConfirmPassword = params.get("ConfirmPassword")
        self._PhoneNum = params.get("PhoneNum")
        self._CountryCode = params.get("CountryCode")
        self._Area = params.get("Area")
        self._VerifyCode = params.get("VerifyCode")
        self._TradeOne = params.get("TradeOne")
        self._TradeTwo = params.get("TradeTwo")
        self._Extended = params.get("Extended")
        self._CustomerName = params.get("CustomerName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAccountResponse(AbstractModel):
    r"""CreateAccount response structure.

    """

    def __init__(self):
        r"""
        :param _Uin: Account UIN
        :type Uin: str
        :param _Reason: Binding Results
        :type Reason: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Uin = None
        self._Reason = None
        self._RequestId = None

    @property
    def Uin(self):
        r"""Account UIN
        :rtype: str
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def Reason(self):
        r"""Binding Results
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason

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
        self._Uin = params.get("Uin")
        self._Reason = params.get("Reason")
        self._RequestId = params.get("RequestId")


class CreateAndSendClientInvitationMailRequest(AbstractModel):
    r"""CreateAndSendClientInvitationMail request structure.

    """

    def __init__(self):
        r"""
        :param _Email: Email address that receives the customer invitation link.
        :type Email: str
        :param _InvitationRole: Invite a role.
Note: if no value is passed, it defaults to the sub - customer.
Client: customer.
SubAgent: second-level reseller.
        :type InvitationRole: str
        :param _MaterialUrl: Specifies the application material.
Note: this field takes effect only in the scenario of inviting a second-level reseller.
        :type MaterialUrl: str
        """
        self._Email = None
        self._InvitationRole = None
        self._MaterialUrl = None

    @property
    def Email(self):
        r"""Email address that receives the customer invitation link.
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def InvitationRole(self):
        r"""Invite a role.
Note: if no value is passed, it defaults to the sub - customer.
Client: customer.
SubAgent: second-level reseller.
        :rtype: str
        """
        return self._InvitationRole

    @InvitationRole.setter
    def InvitationRole(self, InvitationRole):
        self._InvitationRole = InvitationRole

    @property
    def MaterialUrl(self):
        r"""Specifies the application material.
Note: this field takes effect only in the scenario of inviting a second-level reseller.
        :rtype: str
        """
        return self._MaterialUrl

    @MaterialUrl.setter
    def MaterialUrl(self, MaterialUrl):
        self._MaterialUrl = MaterialUrl


    def _deserialize(self, params):
        self._Email = params.get("Email")
        self._InvitationRole = params.get("InvitationRole")
        self._MaterialUrl = params.get("MaterialUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAndSendClientInvitationMailResponse(AbstractModel):
    r"""CreateAndSendClientInvitationMail response structure.

    """

    def __init__(self):
        r"""
        :param _InvitationLink: Specifies the invitation link for the customer.
        :type InvitationLink: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._InvitationLink = None
        self._RequestId = None

    @property
    def InvitationLink(self):
        r"""Specifies the invitation link for the customer.
        :rtype: str
        """
        return self._InvitationLink

    @InvitationLink.setter
    def InvitationLink(self, InvitationLink):
        self._InvitationLink = InvitationLink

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
        self._InvitationLink = params.get("InvitationLink")
        self._RequestId = params.get("RequestId")


class CustomerBillDetailData(AbstractModel):
    r"""Customer bill details

    """

    def __init__(self):
        r"""
        :param _PayerAccountId: Distributor account.
        :type PayerAccountId: int
        :param _OwnerAccountId: Sub-Customer account.
        :type OwnerAccountId: int
        :param _OperatorAccountId: Operator account.
        :type OperatorAccountId: int
        :param _ProductName: Product name.
        :type ProductName: str
        :param _BillingMode: Billing mode
.
yearly/monthly subscription.
Pay-As-You-Go resources.
Standard ri reserved instances.
        :type BillingMode: str
        :param _ProjectName: Project name.
.

        :type ProjectName: str
        :param _Region: Resource region.
        :type Region: str
        :param _AvailabilityZone: Resource availability zone.
        :type AvailabilityZone: str
        :param _InstanceId: Instance id.
        :type InstanceId: str
        :param _InstanceName: Instance name.
        :type InstanceName: str
        :param _SubProductName: Sub-Product name
.

        :type SubProductName: str
        :param _TransactionType: Settlement type.
        :type TransactionType: str
        :param _TransactionId: Transaction flow id.
        :type TransactionId: str
        :param _TransactionTime: Settlement time.

        :type TransactionTime: str
        :param _UsageStartTime: Resource start time.
        :type UsageStartTime: str
        :param _UsageEndTime: Resource end time.
        :type UsageEndTime: str
        :param _ComponentType: Component.
        :type ComponentType: str
        :param _ComponentName: Component name.
        :type ComponentName: str
        :param _ComponentListPrice: Component list price.
        :type ComponentListPrice: str
        :param _ComponentPriceMeasurementUnit: Price unit.
        :type ComponentPriceMeasurementUnit: str
        :param _ComponentUsage: Component usage.
        :type ComponentUsage: str
        :param _ComponentUsageUnit: Component usage unit.
        :type ComponentUsageUnit: str
        :param _UsageDuration: Resource usage duration.
        :type UsageDuration: str
        :param _DurationUnit: duration unit.
        :type DurationUnit: str
        :param _OriginalCost: Total original price.
Original cost = component list price * component usage * usage duration.
        :type OriginalCost: str
        :param _Currency: Currency.
        :type Currency: str
        :param _TotalCost: = Total Amount After Discount - Voucher Deduction
        :type TotalCost: str
        :param _Id: Id identifier.
        :type Id: str
        :param _Tags: Tag information.
        :type Tags: list of TagInfo
        :param _BusinessCode: Product code
        :type BusinessCode: str
        :param _ProductCode: Subproduct code
        :type ProductCode: str
        :param _ComponentCode: Component type code
        :type ComponentCode: str
        :param _ItemCode: Component code
        :type ItemCode: str
        """
        self._PayerAccountId = None
        self._OwnerAccountId = None
        self._OperatorAccountId = None
        self._ProductName = None
        self._BillingMode = None
        self._ProjectName = None
        self._Region = None
        self._AvailabilityZone = None
        self._InstanceId = None
        self._InstanceName = None
        self._SubProductName = None
        self._TransactionType = None
        self._TransactionId = None
        self._TransactionTime = None
        self._UsageStartTime = None
        self._UsageEndTime = None
        self._ComponentType = None
        self._ComponentName = None
        self._ComponentListPrice = None
        self._ComponentPriceMeasurementUnit = None
        self._ComponentUsage = None
        self._ComponentUsageUnit = None
        self._UsageDuration = None
        self._DurationUnit = None
        self._OriginalCost = None
        self._Currency = None
        self._TotalCost = None
        self._Id = None
        self._Tags = None
        self._BusinessCode = None
        self._ProductCode = None
        self._ComponentCode = None
        self._ItemCode = None

    @property
    def PayerAccountId(self):
        r"""Distributor account.
        :rtype: int
        """
        return self._PayerAccountId

    @PayerAccountId.setter
    def PayerAccountId(self, PayerAccountId):
        self._PayerAccountId = PayerAccountId

    @property
    def OwnerAccountId(self):
        r"""Sub-Customer account.
        :rtype: int
        """
        return self._OwnerAccountId

    @OwnerAccountId.setter
    def OwnerAccountId(self, OwnerAccountId):
        self._OwnerAccountId = OwnerAccountId

    @property
    def OperatorAccountId(self):
        r"""Operator account.
        :rtype: int
        """
        return self._OperatorAccountId

    @OperatorAccountId.setter
    def OperatorAccountId(self, OperatorAccountId):
        self._OperatorAccountId = OperatorAccountId

    @property
    def ProductName(self):
        r"""Product name.
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def BillingMode(self):
        r"""Billing mode
.
yearly/monthly subscription.
Pay-As-You-Go resources.
Standard ri reserved instances.
        :rtype: str
        """
        return self._BillingMode

    @BillingMode.setter
    def BillingMode(self, BillingMode):
        self._BillingMode = BillingMode

    @property
    def ProjectName(self):
        r"""Project name.
.

        :rtype: str
        """
        return self._ProjectName

    @ProjectName.setter
    def ProjectName(self, ProjectName):
        self._ProjectName = ProjectName

    @property
    def Region(self):
        r"""Resource region.
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AvailabilityZone(self):
        r"""Resource availability zone.
        :rtype: str
        """
        return self._AvailabilityZone

    @AvailabilityZone.setter
    def AvailabilityZone(self, AvailabilityZone):
        self._AvailabilityZone = AvailabilityZone

    @property
    def InstanceId(self):
        r"""Instance id.
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""Instance name.
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def SubProductName(self):
        r"""Sub-Product name
.

        :rtype: str
        """
        return self._SubProductName

    @SubProductName.setter
    def SubProductName(self, SubProductName):
        self._SubProductName = SubProductName

    @property
    def TransactionType(self):
        r"""Settlement type.
        :rtype: str
        """
        return self._TransactionType

    @TransactionType.setter
    def TransactionType(self, TransactionType):
        self._TransactionType = TransactionType

    @property
    def TransactionId(self):
        r"""Transaction flow id.
        :rtype: str
        """
        return self._TransactionId

    @TransactionId.setter
    def TransactionId(self, TransactionId):
        self._TransactionId = TransactionId

    @property
    def TransactionTime(self):
        r"""Settlement time.

        :rtype: str
        """
        return self._TransactionTime

    @TransactionTime.setter
    def TransactionTime(self, TransactionTime):
        self._TransactionTime = TransactionTime

    @property
    def UsageStartTime(self):
        r"""Resource start time.
        :rtype: str
        """
        return self._UsageStartTime

    @UsageStartTime.setter
    def UsageStartTime(self, UsageStartTime):
        self._UsageStartTime = UsageStartTime

    @property
    def UsageEndTime(self):
        r"""Resource end time.
        :rtype: str
        """
        return self._UsageEndTime

    @UsageEndTime.setter
    def UsageEndTime(self, UsageEndTime):
        self._UsageEndTime = UsageEndTime

    @property
    def ComponentType(self):
        r"""Component.
        :rtype: str
        """
        return self._ComponentType

    @ComponentType.setter
    def ComponentType(self, ComponentType):
        self._ComponentType = ComponentType

    @property
    def ComponentName(self):
        r"""Component name.
        :rtype: str
        """
        return self._ComponentName

    @ComponentName.setter
    def ComponentName(self, ComponentName):
        self._ComponentName = ComponentName

    @property
    def ComponentListPrice(self):
        r"""Component list price.
        :rtype: str
        """
        return self._ComponentListPrice

    @ComponentListPrice.setter
    def ComponentListPrice(self, ComponentListPrice):
        self._ComponentListPrice = ComponentListPrice

    @property
    def ComponentPriceMeasurementUnit(self):
        r"""Price unit.
        :rtype: str
        """
        return self._ComponentPriceMeasurementUnit

    @ComponentPriceMeasurementUnit.setter
    def ComponentPriceMeasurementUnit(self, ComponentPriceMeasurementUnit):
        self._ComponentPriceMeasurementUnit = ComponentPriceMeasurementUnit

    @property
    def ComponentUsage(self):
        r"""Component usage.
        :rtype: str
        """
        return self._ComponentUsage

    @ComponentUsage.setter
    def ComponentUsage(self, ComponentUsage):
        self._ComponentUsage = ComponentUsage

    @property
    def ComponentUsageUnit(self):
        r"""Component usage unit.
        :rtype: str
        """
        return self._ComponentUsageUnit

    @ComponentUsageUnit.setter
    def ComponentUsageUnit(self, ComponentUsageUnit):
        self._ComponentUsageUnit = ComponentUsageUnit

    @property
    def UsageDuration(self):
        r"""Resource usage duration.
        :rtype: str
        """
        return self._UsageDuration

    @UsageDuration.setter
    def UsageDuration(self, UsageDuration):
        self._UsageDuration = UsageDuration

    @property
    def DurationUnit(self):
        r"""duration unit.
        :rtype: str
        """
        return self._DurationUnit

    @DurationUnit.setter
    def DurationUnit(self, DurationUnit):
        self._DurationUnit = DurationUnit

    @property
    def OriginalCost(self):
        r"""Total original price.
Original cost = component list price * component usage * usage duration.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def Currency(self):
        r"""Currency.
        :rtype: str
        """
        return self._Currency

    @Currency.setter
    def Currency(self, Currency):
        self._Currency = Currency

    @property
    def TotalCost(self):
        r"""= Total Amount After Discount - Voucher Deduction
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost

    @property
    def Id(self):
        r"""Id identifier.
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Tags(self):
        r"""Tag information.
        :rtype: list of TagInfo
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def BusinessCode(self):
        r"""Product code
        :rtype: str
        """
        return self._BusinessCode

    @BusinessCode.setter
    def BusinessCode(self, BusinessCode):
        self._BusinessCode = BusinessCode

    @property
    def ProductCode(self):
        r"""Subproduct code
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def ComponentCode(self):
        r"""Component type code
        :rtype: str
        """
        return self._ComponentCode

    @ComponentCode.setter
    def ComponentCode(self, ComponentCode):
        self._ComponentCode = ComponentCode

    @property
    def ItemCode(self):
        r"""Component code
        :rtype: str
        """
        return self._ItemCode

    @ItemCode.setter
    def ItemCode(self, ItemCode):
        self._ItemCode = ItemCode


    def _deserialize(self, params):
        self._PayerAccountId = params.get("PayerAccountId")
        self._OwnerAccountId = params.get("OwnerAccountId")
        self._OperatorAccountId = params.get("OperatorAccountId")
        self._ProductName = params.get("ProductName")
        self._BillingMode = params.get("BillingMode")
        self._ProjectName = params.get("ProjectName")
        self._Region = params.get("Region")
        self._AvailabilityZone = params.get("AvailabilityZone")
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._SubProductName = params.get("SubProductName")
        self._TransactionType = params.get("TransactionType")
        self._TransactionId = params.get("TransactionId")
        self._TransactionTime = params.get("TransactionTime")
        self._UsageStartTime = params.get("UsageStartTime")
        self._UsageEndTime = params.get("UsageEndTime")
        self._ComponentType = params.get("ComponentType")
        self._ComponentName = params.get("ComponentName")
        self._ComponentListPrice = params.get("ComponentListPrice")
        self._ComponentPriceMeasurementUnit = params.get("ComponentPriceMeasurementUnit")
        self._ComponentUsage = params.get("ComponentUsage")
        self._ComponentUsageUnit = params.get("ComponentUsageUnit")
        self._UsageDuration = params.get("UsageDuration")
        self._DurationUnit = params.get("DurationUnit")
        self._OriginalCost = params.get("OriginalCost")
        self._Currency = params.get("Currency")
        self._TotalCost = params.get("TotalCost")
        self._Id = params.get("Id")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = TagInfo()
                obj._deserialize(item)
                self._Tags.append(obj)
        self._BusinessCode = params.get("BusinessCode")
        self._ProductCode = params.get("ProductCode")
        self._ComponentCode = params.get("ComponentCode")
        self._ItemCode = params.get("ItemCode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CustomerOrderData(AbstractModel):
    r"""Data returned by querying the order list of sub-customers

    """

    def __init__(self):
        r"""
        :param _BigDealId: <p>Large order number.</p>
        :type BigDealId: str
        :param _OrderId: <p>Sub-order number.</p>
        :type OrderId: str
        :param _CreateTime: <p>Creation time.</p>
        :type CreateTime: str
        :param _PayTime: <p>Payment time.</p>
        :type PayTime: str
        :param _Status: <p>Order status.</p><p>Valid values:</p><ul><li>1: Unpaid</li><li>2: Processing</li><li>5: Completed</li><li>7: Canceled</li><li>8: Expired</li></ul>
        :type Status: int
        :param _Action: <p>Transaction type.</p><p>Valid values:</p><ul><li>prePurchase: Prepaid new purchase</li><li>preUpgrade: Prepaid upgrade</li><li>preDowngrade: Prepaid downgrade</li><li>preRenew: Prepaid renewal</li><li>preRefund: Prepaid refund</li><li>preModifyBand: Prepaid bandwidth adjustment</li><li>postPurchase: Postpaid new purchase</li><li>postModify: Postpaid configuration change</li></ul>
        :type Action: str
        :param _PayMode: <p>Billing mode.</p><p>Valid values:</p><ul><li>0: Postpaid</li><li>1: Prepaid</li><li>2: Reserved instance</li><li>5: Spot instance</li></ul>
        :type PayMode: int
        :param _PayerUin: <p>Payer uin.</p>
        :type PayerUin: int
        :param _OwnerUin: <p>Order owner uin.</p>
        :type OwnerUin: int
        :param _AdminUin: <p>Group management uin.</p>
        :type AdminUin: int
        :param _OperatorUin: <p>Operator.</p>
        :type OperatorUin: int
        :param _ProductCode: <p>Product code.</p>
        :type ProductCode: str
        :param _ProductName: <p>Product code name.</p>
        :type ProductName: str
        :param _SubProductCode: <p>Subproduct code.</p>
        :type SubProductCode: str
        :param _SubProductName: <p>Subproduct code name.</p>
        :type SubProductName: str
        :param _ResourceId: <p>Resource id.</p>
        :type ResourceId: str
        :param _ProductInfo: <p>Product details.</p>
        :type ProductInfo: list of ProductInfo
        :param _TimeSpan: <p>Duration.</p>
        :type TimeSpan: str
        :param _TimeUnit: <p>Time unit.</p>
        :type TimeUnit: str
        :param _Currency: <p>Currency.</p>
        :type Currency: str
        :param _OriginalCost: <p>Original price.</p>
        :type OriginalCost: str
        :param _DiscountCost: <p>Discounted price.</p>
        :type DiscountCost: str
        :param _VoucherDecline: <p>Voucher expense.</p>
        :type VoucherDecline: str
        :param _Tax: <p>Tax.</p>
        :type Tax: str
        :param _TotalCost: <p>Total amount.</p>
        :type TotalCost: str
        """
        self._BigDealId = None
        self._OrderId = None
        self._CreateTime = None
        self._PayTime = None
        self._Status = None
        self._Action = None
        self._PayMode = None
        self._PayerUin = None
        self._OwnerUin = None
        self._AdminUin = None
        self._OperatorUin = None
        self._ProductCode = None
        self._ProductName = None
        self._SubProductCode = None
        self._SubProductName = None
        self._ResourceId = None
        self._ProductInfo = None
        self._TimeSpan = None
        self._TimeUnit = None
        self._Currency = None
        self._OriginalCost = None
        self._DiscountCost = None
        self._VoucherDecline = None
        self._Tax = None
        self._TotalCost = None

    @property
    def BigDealId(self):
        r"""<p>Large order number.</p>
        :rtype: str
        """
        return self._BigDealId

    @BigDealId.setter
    def BigDealId(self, BigDealId):
        self._BigDealId = BigDealId

    @property
    def OrderId(self):
        r"""<p>Sub-order number.</p>
        :rtype: str
        """
        return self._OrderId

    @OrderId.setter
    def OrderId(self, OrderId):
        self._OrderId = OrderId

    @property
    def CreateTime(self):
        r"""<p>Creation time.</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def PayTime(self):
        r"""<p>Payment time.</p>
        :rtype: str
        """
        return self._PayTime

    @PayTime.setter
    def PayTime(self, PayTime):
        self._PayTime = PayTime

    @property
    def Status(self):
        r"""<p>Order status.</p><p>Valid values:</p><ul><li>1: Unpaid</li><li>2: Processing</li><li>5: Completed</li><li>7: Canceled</li><li>8: Expired</li></ul>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Action(self):
        r"""<p>Transaction type.</p><p>Valid values:</p><ul><li>prePurchase: Prepaid new purchase</li><li>preUpgrade: Prepaid upgrade</li><li>preDowngrade: Prepaid downgrade</li><li>preRenew: Prepaid renewal</li><li>preRefund: Prepaid refund</li><li>preModifyBand: Prepaid bandwidth adjustment</li><li>postPurchase: Postpaid new purchase</li><li>postModify: Postpaid configuration change</li></ul>
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def PayMode(self):
        r"""<p>Billing mode.</p><p>Valid values:</p><ul><li>0: Postpaid</li><li>1: Prepaid</li><li>2: Reserved instance</li><li>5: Spot instance</li></ul>
        :rtype: int
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def PayerUin(self):
        r"""<p>Payer uin.</p>
        :rtype: int
        """
        return self._PayerUin

    @PayerUin.setter
    def PayerUin(self, PayerUin):
        self._PayerUin = PayerUin

    @property
    def OwnerUin(self):
        r"""<p>Order owner uin.</p>
        :rtype: int
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin

    @property
    def AdminUin(self):
        r"""<p>Group management uin.</p>
        :rtype: int
        """
        return self._AdminUin

    @AdminUin.setter
    def AdminUin(self, AdminUin):
        self._AdminUin = AdminUin

    @property
    def OperatorUin(self):
        r"""<p>Operator.</p>
        :rtype: int
        """
        return self._OperatorUin

    @OperatorUin.setter
    def OperatorUin(self, OperatorUin):
        self._OperatorUin = OperatorUin

    @property
    def ProductCode(self):
        r"""<p>Product code.</p>
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def ProductName(self):
        r"""<p>Product code name.</p>
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def SubProductCode(self):
        r"""<p>Subproduct code.</p>
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def SubProductName(self):
        r"""<p>Subproduct code name.</p>
        :rtype: str
        """
        return self._SubProductName

    @SubProductName.setter
    def SubProductName(self, SubProductName):
        self._SubProductName = SubProductName

    @property
    def ResourceId(self):
        r"""<p>Resource id.</p>
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def ProductInfo(self):
        r"""<p>Product details.</p>
        :rtype: list of ProductInfo
        """
        return self._ProductInfo

    @ProductInfo.setter
    def ProductInfo(self, ProductInfo):
        self._ProductInfo = ProductInfo

    @property
    def TimeSpan(self):
        r"""<p>Duration.</p>
        :rtype: str
        """
        return self._TimeSpan

    @TimeSpan.setter
    def TimeSpan(self, TimeSpan):
        self._TimeSpan = TimeSpan

    @property
    def TimeUnit(self):
        r"""<p>Time unit.</p>
        :rtype: str
        """
        return self._TimeUnit

    @TimeUnit.setter
    def TimeUnit(self, TimeUnit):
        self._TimeUnit = TimeUnit

    @property
    def Currency(self):
        r"""<p>Currency.</p>
        :rtype: str
        """
        return self._Currency

    @Currency.setter
    def Currency(self, Currency):
        self._Currency = Currency

    @property
    def OriginalCost(self):
        r"""<p>Original price.</p>
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def DiscountCost(self):
        r"""<p>Discounted price.</p>
        :rtype: str
        """
        return self._DiscountCost

    @DiscountCost.setter
    def DiscountCost(self, DiscountCost):
        self._DiscountCost = DiscountCost

    @property
    def VoucherDecline(self):
        r"""<p>Voucher expense.</p>
        :rtype: str
        """
        return self._VoucherDecline

    @VoucherDecline.setter
    def VoucherDecline(self, VoucherDecline):
        self._VoucherDecline = VoucherDecline

    @property
    def Tax(self):
        r"""<p>Tax.</p>
        :rtype: str
        """
        return self._Tax

    @Tax.setter
    def Tax(self, Tax):
        self._Tax = Tax

    @property
    def TotalCost(self):
        r"""<p>Total amount.</p>
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._BigDealId = params.get("BigDealId")
        self._OrderId = params.get("OrderId")
        self._CreateTime = params.get("CreateTime")
        self._PayTime = params.get("PayTime")
        self._Status = params.get("Status")
        self._Action = params.get("Action")
        self._PayMode = params.get("PayMode")
        self._PayerUin = params.get("PayerUin")
        self._OwnerUin = params.get("OwnerUin")
        self._AdminUin = params.get("AdminUin")
        self._OperatorUin = params.get("OperatorUin")
        self._ProductCode = params.get("ProductCode")
        self._ProductName = params.get("ProductName")
        self._SubProductCode = params.get("SubProductCode")
        self._SubProductName = params.get("SubProductName")
        self._ResourceId = params.get("ResourceId")
        if params.get("ProductInfo") is not None:
            self._ProductInfo = []
            for item in params.get("ProductInfo"):
                obj = ProductInfo()
                obj._deserialize(item)
                self._ProductInfo.append(obj)
        self._TimeSpan = params.get("TimeSpan")
        self._TimeUnit = params.get("TimeUnit")
        self._Currency = params.get("Currency")
        self._OriginalCost = params.get("OriginalCost")
        self._DiscountCost = params.get("DiscountCost")
        self._VoucherDecline = params.get("VoucherDecline")
        self._Tax = params.get("Tax")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillDetailRequest(AbstractModel):
    r"""DescribeBillDetail request structure.

    """

    def __init__(self):
        r"""
        :param _Month: <p>Query month, in the format of YYYY-MM, such as 2023-01</p>
        :type Month: str
        :param _PageSize: <p>Page parameter: number of entries per page. Value range: [1, 200]</p>
        :type PageSize: int
        :param _Page: <p>Page parameter: current page number. The minimum value is 1.</p>
        :type Page: int
        :param _PayMode: <p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :type PayMode: str
        :param _ActionType: <p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew:  Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>recon_increase: Adjustment - compensation</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li><li>preDowngrade: Upgrade/Downgrade</li><li>svp_hour_pay: Hourly Savings Plan fee</li><li>recon_guarantee: Minimum spend deduction</li><li>pre_purchase: New yearly/monthly subscription</li><li>pre_renew: yearly/monthly subscription renewal</li><li>pre_upgrade: Upgrade/Downgrade</li><li>pre_downgrade: Upgrade/Downgrade</li></ul>
        :type ActionType: str
        """
        self._Month = None
        self._PageSize = None
        self._Page = None
        self._PayMode = None
        self._ActionType = None

    @property
    def Month(self):
        r"""<p>Query month, in the format of YYYY-MM, such as 2023-01</p>
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def PageSize(self):
        r"""<p>Page parameter: number of entries per page. Value range: [1, 200]</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Page(self):
        r"""<p>Page parameter: current page number. The minimum value is 1.</p>
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PayMode(self):
        r"""<p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ActionType(self):
        r"""<p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew:  Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>recon_increase: Adjustment - compensation</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li><li>preDowngrade: Upgrade/Downgrade</li><li>svp_hour_pay: Hourly Savings Plan fee</li><li>recon_guarantee: Minimum spend deduction</li><li>pre_purchase: New yearly/monthly subscription</li><li>pre_renew: yearly/monthly subscription renewal</li><li>pre_upgrade: Upgrade/Downgrade</li><li>pre_downgrade: Upgrade/Downgrade</li></ul>
        :rtype: str
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType


    def _deserialize(self, params):
        self._Month = params.get("Month")
        self._PageSize = params.get("PageSize")
        self._Page = params.get("Page")
        self._PayMode = params.get("PayMode")
        self._ActionType = params.get("ActionType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillDetailResponse(AbstractModel):
    r"""DescribeBillDetail response structure.

    """

    def __init__(self):
        r"""
        :param _DetailSet: <p>Data details</p>
        :type DetailSet: list of CustomerBillDetailData
        :param _Total: <p>Total quantity.</p>
        :type Total: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DetailSet = None
        self._Total = None
        self._RequestId = None

    @property
    def DetailSet(self):
        r"""<p>Data details</p>
        :rtype: list of CustomerBillDetailData
        """
        return self._DetailSet

    @DetailSet.setter
    def DetailSet(self, DetailSet):
        self._DetailSet = DetailSet

    @property
    def Total(self):
        r"""<p>Total quantity.</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
        if params.get("DetailSet") is not None:
            self._DetailSet = []
            for item in params.get("DetailSet"):
                obj = CustomerBillDetailData()
                obj._deserialize(item)
                self._DetailSet.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class DescribeBillDownloadUrlRequest(AbstractModel):
    r"""DescribeBillDownloadUrl request structure.

    """

    def __init__(self):
        r"""
        :param _Month: The month to which the bill belongs, formatted as YYYY-MM; the earliest month available for query is June, 2022. Current month's billing data may be inaccurate; please download the current month's bill after it is generated at 1:00 on the 5th of the next month.
        :type Month: str
        :param _FileType: Type of bill. Valid values: L2 or L3
        :type FileType: str
        """
        self._Month = None
        self._FileType = None

    @property
    def Month(self):
        r"""The month to which the bill belongs, formatted as YYYY-MM; the earliest month available for query is June, 2022. Current month's billing data may be inaccurate; please download the current month's bill after it is generated at 1:00 on the 5th of the next month.
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def FileType(self):
        r"""Type of bill. Valid values: L2 or L3
        :rtype: str
        """
        return self._FileType

    @FileType.setter
    def FileType(self, FileType):
        self._FileType = FileType


    def _deserialize(self, params):
        self._Month = params.get("Month")
        self._FileType = params.get("FileType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillDownloadUrlResponse(AbstractModel):
    r"""DescribeBillDownloadUrl response structure.

    """

    def __init__(self):
        r"""
        :param _DownloadUrl: File download link, with a file validity period of 1 hour
        :type DownloadUrl: str
        :param _Ready: File generation status. 0: generating; 1: generated.
        :type Ready: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DownloadUrl = None
        self._Ready = None
        self._RequestId = None

    @property
    def DownloadUrl(self):
        r"""File download link, with a file validity period of 1 hour
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def Ready(self):
        r"""File generation status. 0: generating; 1: generated.
        :rtype: int
        """
        return self._Ready

    @Ready.setter
    def Ready(self, Ready):
        self._Ready = Ready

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
        self._DownloadUrl = params.get("DownloadUrl")
        self._Ready = params.get("Ready")
        self._RequestId = params.get("RequestId")


class DescribeBillSummaryByPayModeRequest(AbstractModel):
    r"""DescribeBillSummaryByPayMode request structure.

    """

    def __init__(self):
        r"""
        :param _BillMonth: Bill month in the format of "yyyy-MM"
        :type BillMonth: str
        :param _CustomerUin: Customer UIN
        :type CustomerUin: int
        """
        self._BillMonth = None
        self._CustomerUin = None

    @property
    def BillMonth(self):
        r"""Bill month in the format of "yyyy-MM"
        :rtype: str
        """
        return self._BillMonth

    @BillMonth.setter
    def BillMonth(self, BillMonth):
        self._BillMonth = BillMonth

    @property
    def CustomerUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._BillMonth = params.get("BillMonth")
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillSummaryByPayModeResponse(AbstractModel):
    r"""DescribeBillSummaryByPayMode response structure.

    """

    def __init__(self):
        r"""
        :param _SummaryOverview: Get the payment mode details of the sub-customer bill summary through the api.
        :type SummaryOverview: list of PayModeSummaryOverviewItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SummaryOverview = None
        self._RequestId = None

    @property
    def SummaryOverview(self):
        r"""Get the payment mode details of the sub-customer bill summary through the api.
        :rtype: list of PayModeSummaryOverviewItem
        """
        return self._SummaryOverview

    @SummaryOverview.setter
    def SummaryOverview(self, SummaryOverview):
        self._SummaryOverview = SummaryOverview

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
        if params.get("SummaryOverview") is not None:
            self._SummaryOverview = []
            for item in params.get("SummaryOverview"):
                obj = PayModeSummaryOverviewItem()
                obj._deserialize(item)
                self._SummaryOverview.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeBillSummaryByProductRequest(AbstractModel):
    r"""DescribeBillSummaryByProduct request structure.

    """

    def __init__(self):
        r"""
        :param _BillMonth: Bill month in the format of "yyyy-MM"
        :type BillMonth: str
        :param _CustomerUin: Customer UIN
        :type CustomerUin: int
        """
        self._BillMonth = None
        self._CustomerUin = None

    @property
    def BillMonth(self):
        r"""Bill month in the format of "yyyy-MM"
        :rtype: str
        """
        return self._BillMonth

    @BillMonth.setter
    def BillMonth(self, BillMonth):
        self._BillMonth = BillMonth

    @property
    def CustomerUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._BillMonth = params.get("BillMonth")
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillSummaryByProductResponse(AbstractModel):
    r"""DescribeBillSummaryByProduct response structure.

    """

    def __init__(self):
        r"""
        :param _SummaryOverview: Detailed information of product dimension.
        :type SummaryOverview: list of BusinessSummaryOverviewItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SummaryOverview = None
        self._RequestId = None

    @property
    def SummaryOverview(self):
        r"""Detailed information of product dimension.
        :rtype: list of BusinessSummaryOverviewItem
        """
        return self._SummaryOverview

    @SummaryOverview.setter
    def SummaryOverview(self, SummaryOverview):
        self._SummaryOverview = SummaryOverview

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
        if params.get("SummaryOverview") is not None:
            self._SummaryOverview = []
            for item in params.get("SummaryOverview"):
                obj = BusinessSummaryOverviewItem()
                obj._deserialize(item)
                self._SummaryOverview.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeBillSummaryByRegionRequest(AbstractModel):
    r"""DescribeBillSummaryByRegion request structure.

    """

    def __init__(self):
        r"""
        :param _BillMonth: Bill month in the format of "yyyy-MM"
        :type BillMonth: str
        :param _CustomerUin: Customer UIN
        :type CustomerUin: int
        """
        self._BillMonth = None
        self._CustomerUin = None

    @property
    def BillMonth(self):
        r"""Bill month in the format of "yyyy-MM"
        :rtype: str
        """
        return self._BillMonth

    @BillMonth.setter
    def BillMonth(self, BillMonth):
        self._BillMonth = BillMonth

    @property
    def CustomerUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._BillMonth = params.get("BillMonth")
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillSummaryByRegionResponse(AbstractModel):
    r"""DescribeBillSummaryByRegion response structure.

    """

    def __init__(self):
        r"""
        :param _SummaryOverview: Get the region details of the customer bill data totaled by region through the api.
        :type SummaryOverview: list of RegionSummaryOverviewItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SummaryOverview = None
        self._RequestId = None

    @property
    def SummaryOverview(self):
        r"""Get the region details of the customer bill data totaled by region through the api.
        :rtype: list of RegionSummaryOverviewItem
        """
        return self._SummaryOverview

    @SummaryOverview.setter
    def SummaryOverview(self, SummaryOverview):
        self._SummaryOverview = SummaryOverview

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
        if params.get("SummaryOverview") is not None:
            self._SummaryOverview = []
            for item in params.get("SummaryOverview"):
                obj = RegionSummaryOverviewItem()
                obj._deserialize(item)
                self._SummaryOverview.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeBillSummaryRequest(AbstractModel):
    r"""DescribeBillSummary request structure.

    """

    def __init__(self):
        r"""
        :param _Month: The month to which the bill belongs, formatted as YYYY-MM.
        :type Month: str
        :param _GroupType: Billing dimension. Optional parameters: product, project, tag
        :type GroupType: str
        :param _TagKey: Tag value list
        :type TagKey: list of str
        """
        self._Month = None
        self._GroupType = None
        self._TagKey = None

    @property
    def Month(self):
        r"""The month to which the bill belongs, formatted as YYYY-MM.
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def GroupType(self):
        r"""Billing dimension. Optional parameters: product, project, tag
        :rtype: str
        """
        return self._GroupType

    @GroupType.setter
    def GroupType(self, GroupType):
        self._GroupType = GroupType

    @property
    def TagKey(self):
        r"""Tag value list
        :rtype: list of str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey


    def _deserialize(self, params):
        self._Month = params.get("Month")
        self._GroupType = params.get("GroupType")
        self._TagKey = params.get("TagKey")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBillSummaryResponse(AbstractModel):
    r"""DescribeBillSummary response structure.

    """

    def __init__(self):
        r"""
        :param _SummaryDetail: Detailed summary by billing dimension.
        :type SummaryDetail: list of SummaryDetails
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._SummaryDetail = None
        self._RequestId = None

    @property
    def SummaryDetail(self):
        r"""Detailed summary by billing dimension.
        :rtype: list of SummaryDetails
        """
        return self._SummaryDetail

    @SummaryDetail.setter
    def SummaryDetail(self, SummaryDetail):
        self._SummaryDetail = SummaryDetail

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
        if params.get("SummaryDetail") is not None:
            self._SummaryDetail = []
            for item in params.get("SummaryDetail"):
                obj = SummaryDetails()
                obj._deserialize(item)
                self._SummaryDetail.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCustomerBillDetailByDayRequest(AbstractModel):
    r"""DescribeCustomerBillDetailByDay request structure.

    """

    def __init__(self):
        r"""
        :param _CustomerUin: Sub-account UIN.
Such as "10000000001"
        :type CustomerUin: int
        :param _Date: Date.
Such as" 2025-06-25".
Please note: Historical daily bill dated before "2025-06-01",cannot be queried.
        :type Date: str
        """
        self._CustomerUin = None
        self._Date = None

    @property
    def CustomerUin(self):
        r"""Sub-account UIN.
Such as "10000000001"
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def Date(self):
        r"""Date.
Such as" 2025-06-25".
Please note: Historical daily bill dated before "2025-06-01",cannot be queried.
        :rtype: str
        """
        return self._Date

    @Date.setter
    def Date(self, Date):
        self._Date = Date


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        self._Date = params.get("Date")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerBillDetailByDayResponse(AbstractModel):
    r"""DescribeCustomerBillDetailByDay response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCost: Total spending.
        :type TotalCost: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCost = None
        self._RequestId = None

    @property
    def TotalCost(self):
        r"""Total spending.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost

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
        self._TotalCost = params.get("TotalCost")
        self._RequestId = params.get("RequestId")


class DescribeCustomerBillDetailRequest(AbstractModel):
    r"""DescribeCustomerBillDetail request structure.

    """

    def __init__(self):
        r"""
        :param _CustomerUin: <p>Sub-customer uin</p>
        :type CustomerUin: int
        :param _Month: <p>Inquiry month, in the format of YYYY-MM, such as 2023-01</p>
        :type Month: str
        :param _PageSize: <p>Pagination parameter: entries per page. Value range: [1, 200]</p>
        :type PageSize: int
        :param _Page: <p>Pagination parameter: current page number. The minimum value is 1.</p>
        :type Page: int
        :param _PayMode: <p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :type PayMode: str
        :param _ActionType: <p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew: Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>recon_increase: Adjustment - compensation</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li><li>preDowngrade: Upgrade/Downgrade</li><li>svp_hour_pay: Hourly Savings Plan fee</li><li>recon_guarantee: Minimum spend deduction</li><li>pre_purchase: New yearly/monthly subscription</li><li>pre_renew: yearly/monthly subscription renewal</li><li>pre_upgrade: Upgrade/Downgrade</li><li>pre_downgrade: Upgrade/Downgrade</li></ul>
        :type ActionType: str
        :param _IsConfirmed: <p>Payment Status<br>0: case-insensitive<br>1: paid<br>2: unpaid</p>
        :type IsConfirmed: str
        """
        self._CustomerUin = None
        self._Month = None
        self._PageSize = None
        self._Page = None
        self._PayMode = None
        self._ActionType = None
        self._IsConfirmed = None

    @property
    def CustomerUin(self):
        r"""<p>Sub-customer uin</p>
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def Month(self):
        r"""<p>Inquiry month, in the format of YYYY-MM, such as 2023-01</p>
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def PageSize(self):
        r"""<p>Pagination parameter: entries per page. Value range: [1, 200]</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Page(self):
        r"""<p>Pagination parameter: current page number. The minimum value is 1.</p>
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PayMode(self):
        r"""<p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ActionType(self):
        r"""<p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew: Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>recon_increase: Adjustment - compensation</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li><li>preDowngrade: Upgrade/Downgrade</li><li>svp_hour_pay: Hourly Savings Plan fee</li><li>recon_guarantee: Minimum spend deduction</li><li>pre_purchase: New yearly/monthly subscription</li><li>pre_renew: yearly/monthly subscription renewal</li><li>pre_upgrade: Upgrade/Downgrade</li><li>pre_downgrade: Upgrade/Downgrade</li></ul>
        :rtype: str
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType

    @property
    def IsConfirmed(self):
        r"""<p>Payment Status<br>0: case-insensitive<br>1: paid<br>2: unpaid</p>
        :rtype: str
        """
        return self._IsConfirmed

    @IsConfirmed.setter
    def IsConfirmed(self, IsConfirmed):
        self._IsConfirmed = IsConfirmed


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        self._Month = params.get("Month")
        self._PageSize = params.get("PageSize")
        self._Page = params.get("Page")
        self._PayMode = params.get("PayMode")
        self._ActionType = params.get("ActionType")
        self._IsConfirmed = params.get("IsConfirmed")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerBillDetailResponse(AbstractModel):
    r"""DescribeCustomerBillDetail response structure.

    """

    def __init__(self):
        r"""
        :param _Total: <p>total number of records</p>
        :type Total: int
        :param _DetailSet: <p>Data details</p>
        :type DetailSet: list of BillDetailData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Total = None
        self._DetailSet = None
        self._RequestId = None

    @property
    def Total(self):
        r"""<p>total number of records</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def DetailSet(self):
        r"""<p>Data details</p>
        :rtype: list of BillDetailData
        """
        return self._DetailSet

    @DetailSet.setter
    def DetailSet(self, DetailSet):
        self._DetailSet = DetailSet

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
        self._Total = params.get("Total")
        if params.get("DetailSet") is not None:
            self._DetailSet = []
            for item in params.get("DetailSet"):
                obj = BillDetailData()
                obj._deserialize(item)
                self._DetailSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCustomerBillDownloadUrlRequest(AbstractModel):
    r"""DescribeCustomerBillDownloadUrl request structure.

    """

    def __init__(self):
        r"""
        :param _Month: The month to which the bill belongs, formatted as yyyy-mm; the earliest month available for query is june, 2022. current month's billing data may be inaccurate; please download the current month's bill after it is generated at 1:00 on the 5th of the next month.
        :type Month: str
        :param _FileType: Bill type. valid values: [billResource, billDetail, billResourcePack, billDetailPack]. `billResource`: resource bill; `billDetail`: detailed bill; `billResourcePack`: resource bill package; `billDetailPack`: detailed bill package.
        :type FileType: str
        :param _CustomerUinType: Customer type. valid values: [Customer, Reseller, ResellerCustomer]. `Customer`: direct customer; `Reseller`: secondary reseller; `ResellerCustomer`: reseller's customers
        :type CustomerUinType: str
        :param _FileLanguage: Language. valid values: [zh_cn, en]. default is `en` (english).
        :type FileLanguage: str
        :param _CustomerUin: Customer uin. when downloading the bill package (FileType is billResourcePack or billDetailPack), CustomerUin is not passed
        :type CustomerUin: int
        """
        self._Month = None
        self._FileType = None
        self._CustomerUinType = None
        self._FileLanguage = None
        self._CustomerUin = None

    @property
    def Month(self):
        r"""The month to which the bill belongs, formatted as yyyy-mm; the earliest month available for query is june, 2022. current month's billing data may be inaccurate; please download the current month's bill after it is generated at 1:00 on the 5th of the next month.
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def FileType(self):
        r"""Bill type. valid values: [billResource, billDetail, billResourcePack, billDetailPack]. `billResource`: resource bill; `billDetail`: detailed bill; `billResourcePack`: resource bill package; `billDetailPack`: detailed bill package.
        :rtype: str
        """
        return self._FileType

    @FileType.setter
    def FileType(self, FileType):
        self._FileType = FileType

    @property
    def CustomerUinType(self):
        r"""Customer type. valid values: [Customer, Reseller, ResellerCustomer]. `Customer`: direct customer; `Reseller`: secondary reseller; `ResellerCustomer`: reseller's customers
        :rtype: str
        """
        return self._CustomerUinType

    @CustomerUinType.setter
    def CustomerUinType(self, CustomerUinType):
        self._CustomerUinType = CustomerUinType

    @property
    def FileLanguage(self):
        r"""Language. valid values: [zh_cn, en]. default is `en` (english).
        :rtype: str
        """
        return self._FileLanguage

    @FileLanguage.setter
    def FileLanguage(self, FileLanguage):
        self._FileLanguage = FileLanguage

    @property
    def CustomerUin(self):
        r"""Customer uin. when downloading the bill package (FileType is billResourcePack or billDetailPack), CustomerUin is not passed
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._Month = params.get("Month")
        self._FileType = params.get("FileType")
        self._CustomerUinType = params.get("CustomerUinType")
        self._FileLanguage = params.get("FileLanguage")
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerBillDownloadUrlResponse(AbstractModel):
    r"""DescribeCustomerBillDownloadUrl response structure.

    """

    def __init__(self):
        r"""
        :param _DownloadUrl: File download link, with a file validity period of 1 hour.
        :type DownloadUrl: str
        :param _Ready: File generation status. 0: generating; 1: generated.
        :type Ready: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DownloadUrl = None
        self._Ready = None
        self._RequestId = None

    @property
    def DownloadUrl(self):
        r"""File download link, with a file validity period of 1 hour.
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def Ready(self):
        r"""File generation status. 0: generating; 1: generated.
        :rtype: int
        """
        return self._Ready

    @Ready.setter
    def Ready(self, Ready):
        self._Ready = Ready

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
        self._DownloadUrl = params.get("DownloadUrl")
        self._Ready = params.get("Ready")
        self._RequestId = params.get("RequestId")


class DescribeCustomerBillSummaryRequest(AbstractModel):
    r"""DescribeCustomerBillSummary request structure.

    """

    def __init__(self):
        r"""
        :param _CustomerUin: <p>Sub-customer uin</p>
        :type CustomerUin: int
        :param _Month: <p>Inquiry month, in the format of YYYY-MM, such as 2023-01</p>
        :type Month: str
        :param _PayMode: <p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :type PayMode: str
        :param _ActionType: <p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew: Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li></ul>
        :type ActionType: str
        :param _IsConfirmed: <p>Payment Status<br>0: case-insensitive<br>1: paid<br>2: unpaid</p>
        :type IsConfirmed: str
        """
        self._CustomerUin = None
        self._Month = None
        self._PayMode = None
        self._ActionType = None
        self._IsConfirmed = None

    @property
    def CustomerUin(self):
        r"""<p>Sub-customer uin</p>
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def Month(self):
        r"""<p>Inquiry month, in the format of YYYY-MM, such as 2023-01</p>
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def PayMode(self):
        r"""<p>Billing mode</p><p>Enumeration values:</p><ul><li>prePay: yearly/monthly subscription</li><li>postPay: Pay-As-You-Go resources</li></ul>
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ActionType(self):
        r"""<p>Transaction type</p><p>Enumeration values:</p><ul><li>prepay_purchase: Purchase</li><li>prepay_renew: Renewal</li><li>prepay_modify: Upgrade/Downgrade</li><li>prepay_return: yearly/monthly subscription refund</li><li>postpay_deduct: Pay-as-you-go</li><li>postpay_deduct_h: Hourly settlement</li><li>postpay_deduct_d: Daily settlement</li><li>postpay_deduct_m: Monthly settlement</li><li>offline_deduct: Offline project deduction</li><li>online_deduct: Offline product deduction</li><li>recon_deduct: Adjustment - deduction</li><li>ripay_purchase: One-off RI Fee</li><li>postpay_deduct_s: Spot</li><li>ri_hour_pay: Hourly RI fee</li><li>prePurchase: New yearly/monthly subscription</li><li>preRenew: yearly/monthly subscription renewal</li><li>preUpgrade: Upgrade/Downgrade</li></ul>
        :rtype: str
        """
        return self._ActionType

    @ActionType.setter
    def ActionType(self, ActionType):
        self._ActionType = ActionType

    @property
    def IsConfirmed(self):
        r"""<p>Payment Status<br>0: case-insensitive<br>1: paid<br>2: unpaid</p>
        :rtype: str
        """
        return self._IsConfirmed

    @IsConfirmed.setter
    def IsConfirmed(self, IsConfirmed):
        self._IsConfirmed = IsConfirmed


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        self._Month = params.get("Month")
        self._PayMode = params.get("PayMode")
        self._ActionType = params.get("ActionType")
        self._IsConfirmed = params.get("IsConfirmed")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerBillSummaryResponse(AbstractModel):
    r"""DescribeCustomerBillSummary response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCost: <p>Total amount</p>
        :type TotalCost: float
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCost = None
        self._RequestId = None

    @property
    def TotalCost(self):
        r"""<p>Total amount</p>
        :rtype: float
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost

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
        self._TotalCost = params.get("TotalCost")
        self._RequestId = params.get("RequestId")


class DescribeCustomerInfoData(AbstractModel):
    r"""Customer information

    """

    def __init__(self):
        r"""
        :param _CustomerUin: Sub-Account uin.
        :type CustomerUin: str
        :param _Email: Contact email.
        :type Email: str
        :param _Phone: Contact phone number.
        :type Phone: str
        :param _Mark: Remarks.
        :type Mark: str
        :param _Name: Display name.
        :type Name: str
        :param _BindTime: Binding time.
        :type BindTime: str
        :param _AccountStatus: Account status.
0: normal.
1: forcibly mandatory (this function is not supported yet).
2: mandatory arrears. 
        :type AccountStatus: str
        :param _AuthStatus: Specifies the identity verification status.
-999: account information not found.
-1: file not uploaded.
0: pending review.
Under review.
Error in review: 2.
3: pass review.
        :type AuthStatus: str
        :param _AuthType: Real-Name type.
-1: default value. no such information. 
0: personal type. 
1: enterprise type.
        :type AuthType: int
        :param _CidRegisterTime: Specifies the registration time of the cid.
        :type CidRegisterTime: str
        :param _UinRegisterTime: Specifies the registration time of the uin.
        :type UinRegisterTime: str
        :param _AuthPassTime: Time when real-name authentication passed.
        :type AuthPassTime: str
        :param _HasExpense: Whether there is consumption.
0: no consumption; 1: consumption.
        :type HasExpense: int
        """
        self._CustomerUin = None
        self._Email = None
        self._Phone = None
        self._Mark = None
        self._Name = None
        self._BindTime = None
        self._AccountStatus = None
        self._AuthStatus = None
        self._AuthType = None
        self._CidRegisterTime = None
        self._UinRegisterTime = None
        self._AuthPassTime = None
        self._HasExpense = None

    @property
    def CustomerUin(self):
        r"""Sub-Account uin.
        :rtype: str
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def Email(self):
        r"""Contact email.
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def Phone(self):
        r"""Contact phone number.
        :rtype: str
        """
        return self._Phone

    @Phone.setter
    def Phone(self, Phone):
        self._Phone = Phone

    @property
    def Mark(self):
        r"""Remarks.
        :rtype: str
        """
        return self._Mark

    @Mark.setter
    def Mark(self, Mark):
        self._Mark = Mark

    @property
    def Name(self):
        r"""Display name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def BindTime(self):
        r"""Binding time.
        :rtype: str
        """
        return self._BindTime

    @BindTime.setter
    def BindTime(self, BindTime):
        self._BindTime = BindTime

    @property
    def AccountStatus(self):
        r"""Account status.
0: normal.
1: forcibly mandatory (this function is not supported yet).
2: mandatory arrears. 
        :rtype: str
        """
        return self._AccountStatus

    @AccountStatus.setter
    def AccountStatus(self, AccountStatus):
        self._AccountStatus = AccountStatus

    @property
    def AuthStatus(self):
        r"""Specifies the identity verification status.
-999: account information not found.
-1: file not uploaded.
0: pending review.
Under review.
Error in review: 2.
3: pass review.
        :rtype: str
        """
        return self._AuthStatus

    @AuthStatus.setter
    def AuthStatus(self, AuthStatus):
        self._AuthStatus = AuthStatus

    @property
    def AuthType(self):
        r"""Real-Name type.
-1: default value. no such information. 
0: personal type. 
1: enterprise type.
        :rtype: int
        """
        return self._AuthType

    @AuthType.setter
    def AuthType(self, AuthType):
        self._AuthType = AuthType

    @property
    def CidRegisterTime(self):
        r"""Specifies the registration time of the cid.
        :rtype: str
        """
        return self._CidRegisterTime

    @CidRegisterTime.setter
    def CidRegisterTime(self, CidRegisterTime):
        self._CidRegisterTime = CidRegisterTime

    @property
    def UinRegisterTime(self):
        r"""Specifies the registration time of the uin.
        :rtype: str
        """
        return self._UinRegisterTime

    @UinRegisterTime.setter
    def UinRegisterTime(self, UinRegisterTime):
        self._UinRegisterTime = UinRegisterTime

    @property
    def AuthPassTime(self):
        r"""Time when real-name authentication passed.
        :rtype: str
        """
        return self._AuthPassTime

    @AuthPassTime.setter
    def AuthPassTime(self, AuthPassTime):
        self._AuthPassTime = AuthPassTime

    @property
    def HasExpense(self):
        r"""Whether there is consumption.
0: no consumption; 1: consumption.
        :rtype: int
        """
        return self._HasExpense

    @HasExpense.setter
    def HasExpense(self, HasExpense):
        self._HasExpense = HasExpense


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        self._Email = params.get("Email")
        self._Phone = params.get("Phone")
        self._Mark = params.get("Mark")
        self._Name = params.get("Name")
        self._BindTime = params.get("BindTime")
        self._AccountStatus = params.get("AccountStatus")
        self._AuthStatus = params.get("AuthStatus")
        self._AuthType = params.get("AuthType")
        self._CidRegisterTime = params.get("CidRegisterTime")
        self._UinRegisterTime = params.get("UinRegisterTime")
        self._AuthPassTime = params.get("AuthPassTime")
        self._HasExpense = params.get("HasExpense")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerInfoRequest(AbstractModel):
    r"""DescribeCustomerInfo request structure.

    """

    def __init__(self):
        r"""
        :param _CustomerUin: List of customer UIN. Array length value: 1-20.
        :type CustomerUin: list of int
        """
        self._CustomerUin = None

    @property
    def CustomerUin(self):
        r"""List of customer UIN. Array length value: 1-20.
        :rtype: list of int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerInfoResponse(AbstractModel):
    r"""DescribeCustomerInfo response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Sub-Customer information.
        :type Data: list of DescribeCustomerInfoData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Sub-Customer information.
        :rtype: list of DescribeCustomerInfoData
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
                obj = DescribeCustomerInfoData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCustomerOrderRequest(AbstractModel):
    r"""DescribeCustomerOrder request structure.

    """

    def __init__(self):
        r"""
        :param _StartTime: <p>Start point of the query time window. Filter by order `create_time`. Must be in the same year as `end_time`.</p><p>Parameter format: Time format yyyy-MM-dd HH:mm:ss, for example, 2026-07-23 15:04:05</p>
        :type StartTime: str
        :param _EndTime: <p>End point of the query time window. Filter by order `create_time`. Must be in the same year as `start_time`.</p><p>Parameter format: Time format yyyy-MM-dd HH:mm:ss, for example, 2026-10-22 15:04:05</p>
        :type EndTime: str
        :param _CustomerUin: <p>UIN of the queried sub-customer.</p>
        :type CustomerUin: int
        :param _CustomerUinType: <p>Sub-customer type: `Customer` = direct sub-customer, `ResellerCustomer` = indirect sub-customer (sub-customer under a second-level distributor). Only a master distributor can pass `ResellerCustomer`; otherwise, no permission is returned. A sub-customer does not need to pass this parameter when querying itself.</p><p>Valid values:</p><ul><li>`Customer`: direct sub-customer</li><li>`ResellerCustomer`: indirect sub-customer</li></ul>
        :type CustomerUinType: str
        :param _PageSize: <p>Number of entries per page.</p><p>Value range: [1, 200]</p><p>Default value: 10</p>
        :type PageSize: int
        :param _Page: <p>Page number.</p>
        :type Page: int
        :param _Status: <p>Order display status. Multiple values are supported with OR: 1 = unpaid, 2 = processing, 5 = completed, 6 = refunded, 7 = canceled, 8 = expired, 9 = shipment failed and refunded. Passing other values returns a parameter error.</p>
        :type Status: list of int
        :param _OrderId: <p>Sub-order number.</p>
        :type OrderId: str
        :param _BigDealId: <p>Main order number.</p>
        :type BigDealId: str
        """
        self._StartTime = None
        self._EndTime = None
        self._CustomerUin = None
        self._CustomerUinType = None
        self._PageSize = None
        self._Page = None
        self._Status = None
        self._OrderId = None
        self._BigDealId = None

    @property
    def StartTime(self):
        r"""<p>Start point of the query time window. Filter by order `create_time`. Must be in the same year as `end_time`.</p><p>Parameter format: Time format yyyy-MM-dd HH:mm:ss, for example, 2026-07-23 15:04:05</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End point of the query time window. Filter by order `create_time`. Must be in the same year as `start_time`.</p><p>Parameter format: Time format yyyy-MM-dd HH:mm:ss, for example, 2026-10-22 15:04:05</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def CustomerUin(self):
        r"""<p>UIN of the queried sub-customer.</p>
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def CustomerUinType(self):
        r"""<p>Sub-customer type: `Customer` = direct sub-customer, `ResellerCustomer` = indirect sub-customer (sub-customer under a second-level distributor). Only a master distributor can pass `ResellerCustomer`; otherwise, no permission is returned. A sub-customer does not need to pass this parameter when querying itself.</p><p>Valid values:</p><ul><li>`Customer`: direct sub-customer</li><li>`ResellerCustomer`: indirect sub-customer</li></ul>
        :rtype: str
        """
        return self._CustomerUinType

    @CustomerUinType.setter
    def CustomerUinType(self, CustomerUinType):
        self._CustomerUinType = CustomerUinType

    @property
    def PageSize(self):
        r"""<p>Number of entries per page.</p><p>Value range: [1, 200]</p><p>Default value: 10</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Page(self):
        r"""<p>Page number.</p>
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def Status(self):
        r"""<p>Order display status. Multiple values are supported with OR: 1 = unpaid, 2 = processing, 5 = completed, 6 = refunded, 7 = canceled, 8 = expired, 9 = shipment failed and refunded. Passing other values returns a parameter error.</p>
        :rtype: list of int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OrderId(self):
        r"""<p>Sub-order number.</p>
        :rtype: str
        """
        return self._OrderId

    @OrderId.setter
    def OrderId(self, OrderId):
        self._OrderId = OrderId

    @property
    def BigDealId(self):
        r"""<p>Main order number.</p>
        :rtype: str
        """
        return self._BigDealId

    @BigDealId.setter
    def BigDealId(self, BigDealId):
        self._BigDealId = BigDealId


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._CustomerUin = params.get("CustomerUin")
        self._CustomerUinType = params.get("CustomerUinType")
        self._PageSize = params.get("PageSize")
        self._Page = params.get("Page")
        self._Status = params.get("Status")
        self._OrderId = params.get("OrderId")
        self._BigDealId = params.get("BigDealId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOrderResponse(AbstractModel):
    r"""DescribeCustomerOrder response structure.

    """

    def __init__(self):
        r"""
        :param _Orders: <p>Order data.</p>
        :type Orders: list of CustomerOrderData
        :param _TotalCount: <p>Total number of orders.</p>
        :type TotalCount: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Orders = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Orders(self):
        r"""<p>Order data.</p>
        :rtype: list of CustomerOrderData
        """
        return self._Orders

    @Orders.setter
    def Orders(self, Orders):
        self._Orders = Orders

    @property
    def TotalCount(self):
        r"""<p>Total number of orders.</p>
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
        if params.get("Orders") is not None:
            self._Orders = []
            for item in params.get("Orders"):
                obj = CustomerOrderData()
                obj._deserialize(item)
                self._Orders.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeCustomerOwnCostExplorerFilterRequest(AbstractModel):
    r"""DescribeCustomerOwnCostExplorerFilter request structure.

    """

    def __init__(self):
        r"""
        :param _StartTime: <p>Start time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months;</p>
        :type StartTime: str
        :param _EndTime: <p>End time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months.</p>
        :type EndTime: str
        :param _PeriodType: <p>Date type</p><p>Enumeration value:</p><ul><li>day: By day</li><li>month: Monthly</li></ul>
        :type PeriodType: str
        """
        self._StartTime = None
        self._EndTime = None
        self._PeriodType = None

    @property
    def StartTime(self):
        r"""<p>Start time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months;</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def PeriodType(self):
        r"""<p>Date type</p><p>Enumeration value:</p><ul><li>day: By day</li><li>month: Monthly</li></ul>
        :rtype: str
        """
        return self._PeriodType

    @PeriodType.setter
    def PeriodType(self, PeriodType):
        self._PeriodType = PeriodType


    def _deserialize(self, params):
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._PeriodType = params.get("PeriodType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOwnCostExplorerFilterResponse(AbstractModel):
    r"""DescribeCustomerOwnCostExplorerFilter response structure.

    """

    def __init__(self):
        r"""
        :param _Data: <p>Filter information</p>
        :type Data: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeFilterDetail`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>Filter information</p>
        :rtype: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeFilterDetail`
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
            self._Data = CostAnalyzeFilterDetail()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeCustomerOwnCostExplorerSummaryRequest(AbstractModel):
    r"""DescribeCustomerOwnCostExplorerSummary request structure.

    """

    def __init__(self):
        r"""
        :param _Dimension: <p>Classification dimension</p><p>Enumeration value:</p><ul><li>Default: Default dimension</li><li>Business: Product</li><li>Product: Subproduct</li><li>Region: Region</li><li>Zone: Availability zone</li><li>ActionType: Transaction type</li><li>PayMode: Payment mode</li><li>Project: Project</li><li>PayerUin: Payer uin</li><li>OwnerUin: Owner uin</li><li>Tag: Tag</li></ul>
        :type Dimension: str
        :param _FeeType: <p>Fee type</p><p>Enumeration value:</p><ul><li>originalCost: Original Cost</li><li>totalCost: Total Cost</li></ul>
        :type FeeType: str
        :param _BillType: <p>Billing mode</p><p>Enumeration value:</p><ul><li>1: Billing statement</li></ul>
        :type BillType: int
        :param _StartTime: <p>Start time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months; when PeriodType is day, the time range is 2 calendar months;</p>
        :type StartTime: str
        :param _EndTime: <p>End time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months.</p>
        :type EndTime: str
        :param _PeriodType: <p>Time type</p><p>Enumeration value:</p><ul><li>day: By day</li><li>month: By month</li></ul>
        :type PeriodType: str
        :param _Page: <p>Page number</p><p>Value range: [1, 10000]</p>
        :type Page: int
        :param _PageSize: <p>Page size</p><p>Value range: [1, 200]</p>
        :type PageSize: int
        :param _TagKey: <p>Tag key of the statistical dimension. When Dimension is Tag, TagKey is required.</p>
        :type TagKey: str
        :param _Filter: Filter

You can pass the data returned by [DescribeCustomerOwnCostExplorerFilter](https://www.tencentcloud.com/document/product/1085/80125) as a parameter to filter the data.
        :type Filter: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeFilter`
        """
        self._Dimension = None
        self._FeeType = None
        self._BillType = None
        self._StartTime = None
        self._EndTime = None
        self._PeriodType = None
        self._Page = None
        self._PageSize = None
        self._TagKey = None
        self._Filter = None

    @property
    def Dimension(self):
        r"""<p>Classification dimension</p><p>Enumeration value:</p><ul><li>Default: Default dimension</li><li>Business: Product</li><li>Product: Subproduct</li><li>Region: Region</li><li>Zone: Availability zone</li><li>ActionType: Transaction type</li><li>PayMode: Payment mode</li><li>Project: Project</li><li>PayerUin: Payer uin</li><li>OwnerUin: Owner uin</li><li>Tag: Tag</li></ul>
        :rtype: str
        """
        return self._Dimension

    @Dimension.setter
    def Dimension(self, Dimension):
        self._Dimension = Dimension

    @property
    def FeeType(self):
        r"""<p>Fee type</p><p>Enumeration value:</p><ul><li>originalCost: Original Cost</li><li>totalCost: Total Cost</li></ul>
        :rtype: str
        """
        return self._FeeType

    @FeeType.setter
    def FeeType(self, FeeType):
        self._FeeType = FeeType

    @property
    def BillType(self):
        r"""<p>Billing mode</p><p>Enumeration value:</p><ul><li>1: Billing statement</li></ul>
        :rtype: int
        """
        return self._BillType

    @BillType.setter
    def BillType(self, BillType):
        self._BillType = BillType

    @property
    def StartTime(self):
        r"""<p>Start time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months; when PeriodType is day, the time range is 2 calendar months;</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>End time</p><p>Parameter format: YYYY-MM-DD hh:mm:ss, for example 2006-01-02 00:00:00</p><p>Input limit: When PeriodType is month, the time range is 6 calendar months. When PeriodType is day, the time range is 2 calendar months.</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def PeriodType(self):
        r"""<p>Time type</p><p>Enumeration value:</p><ul><li>day: By day</li><li>month: By month</li></ul>
        :rtype: str
        """
        return self._PeriodType

    @PeriodType.setter
    def PeriodType(self, PeriodType):
        self._PeriodType = PeriodType

    @property
    def Page(self):
        r"""<p>Page number</p><p>Value range: [1, 10000]</p>
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""<p>Page size</p><p>Value range: [1, 200]</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def TagKey(self):
        r"""<p>Tag key of the statistical dimension. When Dimension is Tag, TagKey is required.</p>
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def Filter(self):
        r"""Filter

You can pass the data returned by [DescribeCustomerOwnCostExplorerFilter](https://www.tencentcloud.com/document/product/1085/80125) as a parameter to filter the data.
        :rtype: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeFilter`
        """
        return self._Filter

    @Filter.setter
    def Filter(self, Filter):
        self._Filter = Filter


    def _deserialize(self, params):
        self._Dimension = params.get("Dimension")
        self._FeeType = params.get("FeeType")
        self._BillType = params.get("BillType")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._PeriodType = params.get("PeriodType")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._TagKey = params.get("TagKey")
        if params.get("Filter") is not None:
            self._Filter = CostAnalyzeFilter()
            self._Filter._deserialize(params.get("Filter"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOwnCostExplorerSummaryResponse(AbstractModel):
    r"""DescribeCustomerOwnCostExplorerSummary response structure.

    """

    def __init__(self):
        r"""
        :param _DimensionName: <p>Classification dimension</p>
        :type DimensionName: str
        :param _Detail: <p>Details</p>
        :type Detail: list of DimensionPeriodData
        :param _TotalDetail: <p>Classification dimension statistics</p>
        :type TotalDetail: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeDimensionData`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DimensionName = None
        self._Detail = None
        self._TotalDetail = None
        self._RequestId = None

    @property
    def DimensionName(self):
        r"""<p>Classification dimension</p>
        :rtype: str
        """
        return self._DimensionName

    @DimensionName.setter
    def DimensionName(self, DimensionName):
        self._DimensionName = DimensionName

    @property
    def Detail(self):
        r"""<p>Details</p>
        :rtype: list of DimensionPeriodData
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail

    @property
    def TotalDetail(self):
        r"""<p>Classification dimension statistics</p>
        :rtype: :class:`tencentcloud.intlpartnersmgt.v20220928.models.CostAnalyzeDimensionData`
        """
        return self._TotalDetail

    @TotalDetail.setter
    def TotalDetail(self, TotalDetail):
        self._TotalDetail = TotalDetail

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
        self._DimensionName = params.get("DimensionName")
        if params.get("Detail") is not None:
            self._Detail = []
            for item in params.get("Detail"):
                obj = DimensionPeriodData()
                obj._deserialize(item)
                self._Detail.append(obj)
        if params.get("TotalDetail") is not None:
            self._TotalDetail = CostAnalyzeDimensionData()
            self._TotalDetail._deserialize(params.get("TotalDetail"))
        self._RequestId = params.get("RequestId")


class DescribeCustomerOwnVoucherItem(AbstractModel):
    r"""Voucher data.

    """

    def __init__(self):
        r"""
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        :param _CustomerUin: Sub-account UIN
        :type CustomerUin: int
        :param _VoucherStatus: Voucher status: Issued/Used/Expired/Invalidated.
        :type VoucherStatus: str
        :param _RemainingAmount: Remaining amount.
        :type RemainingAmount: float
        :param _TotalAmount: Denomination.
        :type TotalAmount: float
        :param _PaymentMode: Payment mode. valid values: AllPayment, Prepaid, and Postpaid.
        :type PaymentMode: str
        :param _ProductScope: Applicable product: AllProducts/SpecifyProducts/SpecifyProductsBlacklist.
        :type ProductScope: str
        :param _EffectiveTime: Start time.
        :type EffectiveTime: str
        :param _ExpireTime: End time.
        :type ExpireTime: str
        """
        self._VoucherId = None
        self._CustomerUin = None
        self._VoucherStatus = None
        self._RemainingAmount = None
        self._TotalAmount = None
        self._PaymentMode = None
        self._ProductScope = None
        self._EffectiveTime = None
        self._ExpireTime = None

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def CustomerUin(self):
        r"""Sub-account UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def VoucherStatus(self):
        r"""Voucher status: Issued/Used/Expired/Invalidated.
        :rtype: str
        """
        return self._VoucherStatus

    @VoucherStatus.setter
    def VoucherStatus(self, VoucherStatus):
        self._VoucherStatus = VoucherStatus

    @property
    def RemainingAmount(self):
        r"""Remaining amount.
        :rtype: float
        """
        return self._RemainingAmount

    @RemainingAmount.setter
    def RemainingAmount(self, RemainingAmount):
        self._RemainingAmount = RemainingAmount

    @property
    def TotalAmount(self):
        r"""Denomination.
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def PaymentMode(self):
        r"""Payment mode. valid values: AllPayment, Prepaid, and Postpaid.
        :rtype: str
        """
        return self._PaymentMode

    @PaymentMode.setter
    def PaymentMode(self, PaymentMode):
        self._PaymentMode = PaymentMode

    @property
    def ProductScope(self):
        r"""Applicable product: AllProducts/SpecifyProducts/SpecifyProductsBlacklist.
        :rtype: str
        """
        return self._ProductScope

    @ProductScope.setter
    def ProductScope(self, ProductScope):
        self._ProductScope = ProductScope

    @property
    def EffectiveTime(self):
        r"""Start time.
        :rtype: str
        """
        return self._EffectiveTime

    @EffectiveTime.setter
    def EffectiveTime(self, EffectiveTime):
        self._EffectiveTime = EffectiveTime

    @property
    def ExpireTime(self):
        r"""End time.
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime


    def _deserialize(self, params):
        self._VoucherId = params.get("VoucherId")
        self._CustomerUin = params.get("CustomerUin")
        self._VoucherStatus = params.get("VoucherStatus")
        self._RemainingAmount = params.get("RemainingAmount")
        self._TotalAmount = params.get("TotalAmount")
        self._PaymentMode = params.get("PaymentMode")
        self._ProductScope = params.get("ProductScope")
        self._EffectiveTime = params.get("EffectiveTime")
        self._ExpireTime = params.get("ExpireTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOwnVoucherListRequest(AbstractModel):
    r"""DescribeCustomerOwnVoucherList request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number, starts from 1.
        :type Page: int
        :param _PageSize: Number of items per page. value range: 1-100.
        :type PageSize: int
        :param _VoucherStatus: Voucher status. valid values: Issued, Used, Expired, Invalidated.
        :type VoucherStatus: str
        :param _PaymentMode: Payment mode. valid values: AllPayment, Prepaid, Postpaid.
        :type PaymentMode: str
        :param _ProductScope: Applicable product. valid values: AllProducts, SpecifyProducts, SpecifyProductsBlacklist.
        :type ProductScope: str
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        """
        self._Page = None
        self._PageSize = None
        self._VoucherStatus = None
        self._PaymentMode = None
        self._ProductScope = None
        self._VoucherId = None

    @property
    def Page(self):
        r"""Page number, starts from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of items per page. value range: 1-100.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def VoucherStatus(self):
        r"""Voucher status. valid values: Issued, Used, Expired, Invalidated.
        :rtype: str
        """
        return self._VoucherStatus

    @VoucherStatus.setter
    def VoucherStatus(self, VoucherStatus):
        self._VoucherStatus = VoucherStatus

    @property
    def PaymentMode(self):
        r"""Payment mode. valid values: AllPayment, Prepaid, Postpaid.
        :rtype: str
        """
        return self._PaymentMode

    @PaymentMode.setter
    def PaymentMode(self, PaymentMode):
        self._PaymentMode = PaymentMode

    @property
    def ProductScope(self):
        r"""Applicable product. valid values: AllProducts, SpecifyProducts, SpecifyProductsBlacklist.
        :rtype: str
        """
        return self._ProductScope

    @ProductScope.setter
    def ProductScope(self, ProductScope):
        self._ProductScope = ProductScope

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._VoucherStatus = params.get("VoucherStatus")
        self._PaymentMode = params.get("PaymentMode")
        self._ProductScope = params.get("ProductScope")
        self._VoucherId = params.get("VoucherId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOwnVoucherListResponse(AbstractModel):
    r"""DescribeCustomerOwnVoucherList response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: Total number of the list.
        :type TotalCount: int
        :param _Data: Voucher information description.
        :type Data: list of DescribeCustomerOwnVoucherItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Data = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""Total number of the list.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Data(self):
        r"""Voucher information description.
        :rtype: list of DescribeCustomerOwnVoucherItem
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
        self._TotalCount = params.get("TotalCount")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeCustomerOwnVoucherItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCustomerOwnVoucherUsageDetailsRequest(AbstractModel):
    r"""DescribeCustomerOwnVoucherUsageDetails request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number, starting from 1
        :type Page: int
        :param _PageSize: Number of items per page, range 1-100
        :type PageSize: int
        :param _VoucherId: Voucher ID
        :type VoucherId: int
        :param _Month: Voucher usage month
        :type Month: str
        """
        self._Page = None
        self._PageSize = None
        self._VoucherId = None
        self._Month = None

    @property
    def Page(self):
        r"""Page number, starting from 1
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of items per page, range 1-100
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def VoucherId(self):
        r"""Voucher ID
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def Month(self):
        r"""Voucher usage month
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._VoucherId = params.get("VoucherId")
        self._Month = params.get("Month")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerOwnVoucherUsageDetailsResponse(AbstractModel):
    r"""DescribeCustomerOwnVoucherUsageDetails response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Voucher information details
        :type Data: list of UsageDetail
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        :param _TotalAmount: Total voucher amount
        :type TotalAmount: float
        :param _RemainAmount: Voucher balance
        :type RemainAmount: float
        :param _TotalRecordsCount: Total number of records
        :type TotalRecordsCount: int
        :param _Month: Voucher Usage Month
        :type Month: str
        :param _RecordsCountByMonth: Number of records in the current month
        :type RecordsCountByMonth: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._VoucherId = None
        self._TotalAmount = None
        self._RemainAmount = None
        self._TotalRecordsCount = None
        self._Month = None
        self._RecordsCountByMonth = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Voucher information details
        :rtype: list of UsageDetail
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def TotalAmount(self):
        r"""Total voucher amount
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def RemainAmount(self):
        r"""Voucher balance
        :rtype: float
        """
        return self._RemainAmount

    @RemainAmount.setter
    def RemainAmount(self, RemainAmount):
        self._RemainAmount = RemainAmount

    @property
    def TotalRecordsCount(self):
        r"""Total number of records
        :rtype: int
        """
        return self._TotalRecordsCount

    @TotalRecordsCount.setter
    def TotalRecordsCount(self, TotalRecordsCount):
        self._TotalRecordsCount = TotalRecordsCount

    @property
    def Month(self):
        r"""Voucher Usage Month
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def RecordsCountByMonth(self):
        r"""Number of records in the current month
        :rtype: int
        """
        return self._RecordsCountByMonth

    @RecordsCountByMonth.setter
    def RecordsCountByMonth(self, RecordsCountByMonth):
        self._RecordsCountByMonth = RecordsCountByMonth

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
                obj = UsageDetail()
                obj._deserialize(item)
                self._Data.append(obj)
        self._VoucherId = params.get("VoucherId")
        self._TotalAmount = params.get("TotalAmount")
        self._RemainAmount = params.get("RemainAmount")
        self._TotalRecordsCount = params.get("TotalRecordsCount")
        self._Month = params.get("Month")
        self._RecordsCountByMonth = params.get("RecordsCountByMonth")
        self._RequestId = params.get("RequestId")


class DescribeCustomerUinData(AbstractModel):
    r"""List of customer UINs

    """

    def __init__(self):
        r"""
        :param _CustomerUin: Customer UIN Note: This field may return null, indicating that no valid values can be obtained.
        :type CustomerUin: str
        """
        self._CustomerUin = None

    @property
    def CustomerUin(self):
        r"""Customer UIN Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: str
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin


    def _deserialize(self, params):
        self._CustomerUin = params.get("CustomerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerUinRequest(AbstractModel):
    r"""DescribeCustomerUin request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number
        :type Page: int
        :param _PageSize: Number of data entries per page
        :type PageSize: int
        """
        self._Page = None
        self._PageSize = None

    @property
    def Page(self):
        r"""Page number
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of data entries per page
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerUinResponse(AbstractModel):
    r"""DescribeCustomerUin response structure.

    """

    def __init__(self):
        r"""
        :param _Data: List of customer UINs Note: This field may return null, indicating that no valid values can be obtained.
        :type Data: list of DescribeCustomerUinData
        :param _Total: The number of customers
        :type Total: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._Total = None
        self._RequestId = None

    @property
    def Data(self):
        r"""List of customer UINs Note: This field may return null, indicating that no valid values can be obtained.
        :rtype: list of DescribeCustomerUinData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Total(self):
        r"""The number of customers
        :rtype: str
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
                obj = DescribeCustomerUinData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class DescribeCustomerVoucherItem(AbstractModel):
    r"""Voucher data.

    """

    def __init__(self):
        r"""
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        :param _CustomerUin: Sub-account UIN
        :type CustomerUin: int
        :param _VoucherStatus: Voucher status: Issued/Used/Expired/Invalidated.
        :type VoucherStatus: str
        :param _RemainingAmount: Remaining amount.
        :type RemainingAmount: float
        :param _TotalAmount: Denomination.
        :type TotalAmount: float
        :param _Usage: Purpose: ProductTrial/CustomerOffer.
        :type Usage: str
        :param _PaymentMode: Payment mode. valid values: AllPayment, Prepaid, and Postpaid.
        :type PaymentMode: str
        :param _ProductScope: Applicable product: AllProducts/SpecifyProducts/SpecifyProductsBlacklist.
        :type ProductScope: str
        :param _EffectiveTime: Start time.
        :type EffectiveTime: str
        :param _ExpireTime: End time.
        :type ExpireTime: str
        :param _ApplyReason: Application notes
        :type ApplyReason: str
        """
        self._VoucherId = None
        self._CustomerUin = None
        self._VoucherStatus = None
        self._RemainingAmount = None
        self._TotalAmount = None
        self._Usage = None
        self._PaymentMode = None
        self._ProductScope = None
        self._EffectiveTime = None
        self._ExpireTime = None
        self._ApplyReason = None

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def CustomerUin(self):
        r"""Sub-account UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def VoucherStatus(self):
        r"""Voucher status: Issued/Used/Expired/Invalidated.
        :rtype: str
        """
        return self._VoucherStatus

    @VoucherStatus.setter
    def VoucherStatus(self, VoucherStatus):
        self._VoucherStatus = VoucherStatus

    @property
    def RemainingAmount(self):
        r"""Remaining amount.
        :rtype: float
        """
        return self._RemainingAmount

    @RemainingAmount.setter
    def RemainingAmount(self, RemainingAmount):
        self._RemainingAmount = RemainingAmount

    @property
    def TotalAmount(self):
        r"""Denomination.
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def Usage(self):
        r"""Purpose: ProductTrial/CustomerOffer.
        :rtype: str
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage

    @property
    def PaymentMode(self):
        r"""Payment mode. valid values: AllPayment, Prepaid, and Postpaid.
        :rtype: str
        """
        return self._PaymentMode

    @PaymentMode.setter
    def PaymentMode(self, PaymentMode):
        self._PaymentMode = PaymentMode

    @property
    def ProductScope(self):
        r"""Applicable product: AllProducts/SpecifyProducts/SpecifyProductsBlacklist.
        :rtype: str
        """
        return self._ProductScope

    @ProductScope.setter
    def ProductScope(self, ProductScope):
        self._ProductScope = ProductScope

    @property
    def EffectiveTime(self):
        r"""Start time.
        :rtype: str
        """
        return self._EffectiveTime

    @EffectiveTime.setter
    def EffectiveTime(self, EffectiveTime):
        self._EffectiveTime = EffectiveTime

    @property
    def ExpireTime(self):
        r"""End time.
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def ApplyReason(self):
        r"""Application notes
        :rtype: str
        """
        return self._ApplyReason

    @ApplyReason.setter
    def ApplyReason(self, ApplyReason):
        self._ApplyReason = ApplyReason


    def _deserialize(self, params):
        self._VoucherId = params.get("VoucherId")
        self._CustomerUin = params.get("CustomerUin")
        self._VoucherStatus = params.get("VoucherStatus")
        self._RemainingAmount = params.get("RemainingAmount")
        self._TotalAmount = params.get("TotalAmount")
        self._Usage = params.get("Usage")
        self._PaymentMode = params.get("PaymentMode")
        self._ProductScope = params.get("ProductScope")
        self._EffectiveTime = params.get("EffectiveTime")
        self._ExpireTime = params.get("ExpireTime")
        self._ApplyReason = params.get("ApplyReason")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerVoucherListRequest(AbstractModel):
    r"""DescribeCustomerVoucherList request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number, starts from 1.
        :type Page: int
        :param _PageSize: Number of items per page. value range: 1-100.
        :type PageSize: int
        :param _CustomerUin: Customer UIN.
        :type CustomerUin: int
        :param _VoucherStatus: Voucher status. valid values: Issued, Used, Expired, Invalidated.
        :type VoucherStatus: str
        :param _PaymentMode: Payment mode. valid values: AllPayment, Prepaid, Postpaid.
        :type PaymentMode: str
        :param _Usage: valid values: ProductTrial, CustomerOffer.
        :type Usage: str
        :param _ProductScope: Applicable product. valid values: AllProducts, SpecifyProducts, SpecifyProductsBlacklist.
        :type ProductScope: str
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        """
        self._Page = None
        self._PageSize = None
        self._CustomerUin = None
        self._VoucherStatus = None
        self._PaymentMode = None
        self._Usage = None
        self._ProductScope = None
        self._VoucherId = None

    @property
    def Page(self):
        r"""Page number, starts from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of items per page. value range: 1-100.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def CustomerUin(self):
        r"""Customer UIN.
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def VoucherStatus(self):
        r"""Voucher status. valid values: Issued, Used, Expired, Invalidated.
        :rtype: str
        """
        return self._VoucherStatus

    @VoucherStatus.setter
    def VoucherStatus(self, VoucherStatus):
        self._VoucherStatus = VoucherStatus

    @property
    def PaymentMode(self):
        r"""Payment mode. valid values: AllPayment, Prepaid, Postpaid.
        :rtype: str
        """
        return self._PaymentMode

    @PaymentMode.setter
    def PaymentMode(self, PaymentMode):
        self._PaymentMode = PaymentMode

    @property
    def Usage(self):
        r"""valid values: ProductTrial, CustomerOffer.
        :rtype: str
        """
        return self._Usage

    @Usage.setter
    def Usage(self, Usage):
        self._Usage = Usage

    @property
    def ProductScope(self):
        r"""Applicable product. valid values: AllProducts, SpecifyProducts, SpecifyProductsBlacklist.
        :rtype: str
        """
        return self._ProductScope

    @ProductScope.setter
    def ProductScope(self, ProductScope):
        self._ProductScope = ProductScope

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._CustomerUin = params.get("CustomerUin")
        self._VoucherStatus = params.get("VoucherStatus")
        self._PaymentMode = params.get("PaymentMode")
        self._Usage = params.get("Usage")
        self._ProductScope = params.get("ProductScope")
        self._VoucherId = params.get("VoucherId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerVoucherListResponse(AbstractModel):
    r"""DescribeCustomerVoucherList response structure.

    """

    def __init__(self):
        r"""
        :param _TotalCount: Total number of the list.
        :type TotalCount: int
        :param _Data: Voucher information description.
        :type Data: list of DescribeCustomerVoucherItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TotalCount = None
        self._Data = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""Total number of the list.
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Data(self):
        r"""Voucher information description.
        :rtype: list of DescribeCustomerVoucherItem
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
        self._TotalCount = params.get("TotalCount")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeCustomerVoucherItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeCustomerVoucherUsageDetailsRequest(AbstractModel):
    r"""DescribeCustomerVoucherUsageDetails request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number, starting from 1
        :type Page: int
        :param _PageSize: Number of items per page, range 1-100
        :type PageSize: int
        :param _CustomerUin: Customer UIN
        :type CustomerUin: int
        :param _VoucherId: Voucher ID
        :type VoucherId: int
        :param _Month: Voucher Usage Month
        :type Month: str
        """
        self._Page = None
        self._PageSize = None
        self._CustomerUin = None
        self._VoucherId = None
        self._Month = None

    @property
    def Page(self):
        r"""Page number, starting from 1
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of items per page, range 1-100
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def CustomerUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def VoucherId(self):
        r"""Voucher ID
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def Month(self):
        r"""Voucher Usage Month
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._CustomerUin = params.get("CustomerUin")
        self._VoucherId = params.get("VoucherId")
        self._Month = params.get("Month")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCustomerVoucherUsageDetailsResponse(AbstractModel):
    r"""DescribeCustomerVoucherUsageDetails response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Voucher information details
        :type Data: list of UsageDetail
        :param _CustomerUin: Customer UIN
        :type CustomerUin: int
        :param _VoucherId: Voucher ID.
        :type VoucherId: int
        :param _TotalAmount: Total voucher amount
        :type TotalAmount: float
        :param _RemainAmount: Voucher balance
        :type RemainAmount: float
        :param _TotalRecordsCount: Total number of records
        :type TotalRecordsCount: int
        :param _Month: Voucher Usage Month
        :type Month: str
        :param _RecordsCountByMonth: Number of records in the current month
        :type RecordsCountByMonth: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._CustomerUin = None
        self._VoucherId = None
        self._TotalAmount = None
        self._RemainAmount = None
        self._TotalRecordsCount = None
        self._Month = None
        self._RecordsCountByMonth = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Voucher information details
        :rtype: list of UsageDetail
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def CustomerUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._CustomerUin

    @CustomerUin.setter
    def CustomerUin(self, CustomerUin):
        self._CustomerUin = CustomerUin

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: int
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def TotalAmount(self):
        r"""Total voucher amount
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def RemainAmount(self):
        r"""Voucher balance
        :rtype: float
        """
        return self._RemainAmount

    @RemainAmount.setter
    def RemainAmount(self, RemainAmount):
        self._RemainAmount = RemainAmount

    @property
    def TotalRecordsCount(self):
        r"""Total number of records
        :rtype: int
        """
        return self._TotalRecordsCount

    @TotalRecordsCount.setter
    def TotalRecordsCount(self, TotalRecordsCount):
        self._TotalRecordsCount = TotalRecordsCount

    @property
    def Month(self):
        r"""Voucher Usage Month
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def RecordsCountByMonth(self):
        r"""Number of records in the current month
        :rtype: int
        """
        return self._RecordsCountByMonth

    @RecordsCountByMonth.setter
    def RecordsCountByMonth(self, RecordsCountByMonth):
        self._RecordsCountByMonth = RecordsCountByMonth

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
                obj = UsageDetail()
                obj._deserialize(item)
                self._Data.append(obj)
        self._CustomerUin = params.get("CustomerUin")
        self._VoucherId = params.get("VoucherId")
        self._TotalAmount = params.get("TotalAmount")
        self._RemainAmount = params.get("RemainAmount")
        self._TotalRecordsCount = params.get("TotalRecordsCount")
        self._Month = params.get("Month")
        self._RecordsCountByMonth = params.get("RecordsCountByMonth")
        self._RequestId = params.get("RequestId")


class DescribeRebateDownloadUrlRequest(AbstractModel):
    r"""DescribeRebateDownloadUrl request structure.

    """

    def __init__(self):
        r"""
        :param _Month: Month of the commission bill. Format: YYYY-MM.
        :type Month: str
        :param _FileType: Bill file type. Valid value: CommissionDetail.
        :type FileType: str
        """
        self._Month = None
        self._FileType = None

    @property
    def Month(self):
        r"""Month of the commission bill. Format: YYYY-MM.
        :rtype: str
        """
        return self._Month

    @Month.setter
    def Month(self, Month):
        self._Month = Month

    @property
    def FileType(self):
        r"""Bill file type. Valid value: CommissionDetail.
        :rtype: str
        """
        return self._FileType

    @FileType.setter
    def FileType(self, FileType):
        self._FileType = FileType


    def _deserialize(self, params):
        self._Month = params.get("Month")
        self._FileType = params.get("FileType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRebateDownloadUrlResponse(AbstractModel):
    r"""DescribeRebateDownloadUrl response structure.

    """

    def __init__(self):
        r"""
        :param _DownloadUrl: File download link, with a file validity period of 1 hour.
        :type DownloadUrl: str
        :param _Ready: File generation status. 0: generating; 1: generated.
        :type Ready: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._DownloadUrl = None
        self._Ready = None
        self._RequestId = None

    @property
    def DownloadUrl(self):
        r"""File download link, with a file validity period of 1 hour.
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def Ready(self):
        r"""File generation status. 0: generating; 1: generated.
        :rtype: int
        """
        return self._Ready

    @Ready.setter
    def Ready(self, Ready):
        self._Ready = Ready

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
        self._DownloadUrl = params.get("DownloadUrl")
        self._Ready = params.get("Ready")
        self._RequestId = params.get("RequestId")


class DimensionPeriodData(AbstractModel):
    r"""Cost dimension periodic data

    """

    def __init__(self):
        r"""
        :param _Name: <p>Function name by dimensional classification</p>
        :type Name: str
        :param _Code: <p>code corresponding to the function name after dimensional classification</p>
        :type Code: str
        :param _SumCost: <p>Sum value of the current group</p>
        :type SumCost: str
        :param _ItemDetail: <p>Amount statistics by date grouping</p>
        :type ItemDetail: list of PeriodItemDetail
        """
        self._Name = None
        self._Code = None
        self._SumCost = None
        self._ItemDetail = None

    @property
    def Name(self):
        r"""<p>Function name by dimensional classification</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Code(self):
        r"""<p>code corresponding to the function name after dimensional classification</p>
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def SumCost(self):
        r"""<p>Sum value of the current group</p>
        :rtype: str
        """
        return self._SumCost

    @SumCost.setter
    def SumCost(self, SumCost):
        self._SumCost = SumCost

    @property
    def ItemDetail(self):
        r"""<p>Amount statistics by date grouping</p>
        :rtype: list of PeriodItemDetail
        """
        return self._ItemDetail

    @ItemDetail.setter
    def ItemDetail(self, ItemDetail):
        self._ItemDetail = ItemDetail


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Code = params.get("Code")
        self._SumCost = params.get("SumCost")
        if params.get("ItemDetail") is not None:
            self._ItemDetail = []
            for item in params.get("ItemDetail"):
                obj = PeriodItemDetail()
                obj._deserialize(item)
                self._ItemDetail.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForceQNRequest(AbstractModel):
    r"""ForceQN request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUin: Sub-account UIN
        :type ClientUin: int
        :param _Type: 0: Normal  2: Forced service suspension
        :type Type: int
        """
        self._ClientUin = None
        self._Type = None

    @property
    def ClientUin(self):
        r"""Sub-account UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Type(self):
        r"""0: Normal  2: Forced service suspension
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForceQNResponse(AbstractModel):
    r"""ForceQN response structure.

    """

    def __init__(self):
        r"""
        :param _C: Status (deprecated).
        :type C: int
        :param _M: Msg (deprecated).
        :type M: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._C = None
        self._M = None
        self._RequestId = None

    @property
    def C(self):
        warnings.warn("parameter `C` is deprecated", DeprecationWarning) 

        r"""Status (deprecated).
        :rtype: int
        """
        return self._C

    @C.setter
    def C(self, C):
        warnings.warn("parameter `C` is deprecated", DeprecationWarning) 

        self._C = C

    @property
    def M(self):
        warnings.warn("parameter `M` is deprecated", DeprecationWarning) 

        r"""Msg (deprecated).
        :rtype: str
        """
        return self._M

    @M.setter
    def M(self, M):
        warnings.warn("parameter `M` is deprecated", DeprecationWarning) 

        self._M = M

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
        self._C = params.get("C")
        self._M = params.get("M")
        self._RequestId = params.get("RequestId")


class GetCountryCodesRequest(AbstractModel):
    r"""GetCountryCodes request structure.

    """


class GetCountryCodesResponse(AbstractModel):
    r"""GetCountryCodes response structure.

    """

    def __init__(self):
        r"""
        :param _Data: List of country/region codes
        :type Data: list of CountryCodeItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""List of country/region codes
        :rtype: list of CountryCodeItem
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
                obj = CountryCodeItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class GetTradeConfigListRequest(AbstractModel):
    r"""GetTradeConfigList request structure.

    """


class GetTradeConfigListResponse(AbstractModel):
    r"""GetTradeConfigList response structure.

    """

    def __init__(self):
        r"""
        :param _TradeList: Industry information.
        :type TradeList: list of TradeOneNode
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._TradeList = None
        self._RequestId = None

    @property
    def TradeList(self):
        r"""Industry information.
        :rtype: list of TradeOneNode
        """
        return self._TradeList

    @TradeList.setter
    def TradeList(self, TradeList):
        self._TradeList = TradeList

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
        if params.get("TradeList") is not None:
            self._TradeList = []
            for item in params.get("TradeList"):
                obj = TradeOneNode()
                obj._deserialize(item)
                self._TradeList.append(obj)
        self._RequestId = params.get("RequestId")


class ModifyClientRemarkRequest(AbstractModel):
    r"""ModifyClientRemark request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer UIN
        :type ClientUin: str
        :param _Remark: New customer remarks
        :type Remark: str
        """
        self._ClientUin = None
        self._Remark = None

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: str
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Remark(self):
        r"""New customer remarks
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._Remark = params.get("Remark")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyClientRemarkResponse(AbstractModel):
    r"""ModifyClientRemark response structure.

    """

    def __init__(self):
        r"""
        :param _ClientRemark: If successful, returns the new customer remarks
        :type ClientRemark: str
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ClientRemark = None
        self._RequestId = None

    @property
    def ClientRemark(self):
        r"""If successful, returns the new customer remarks
        :rtype: str
        """
        return self._ClientRemark

    @ClientRemark.setter
    def ClientRemark(self, ClientRemark):
        self._ClientRemark = ClientRemark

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
        self._ClientRemark = params.get("ClientRemark")
        self._RequestId = params.get("RequestId")


class PayModeSummaryOverviewItem(AbstractModel):
    r"""Payment mode details in the customer bill data totaled by payment mode

    """

    def __init__(self):
        r"""
        :param _PayMode: Payment mode.
        :type PayMode: str
        :param _PayModeName: Payment mode name.
        :type PayModeName: str
        :param _OriginalCost: Actual total consumption, up to 8 decimal places.
        :type OriginalCost: str
        :param _Detail: Bill details in each payment mode.
        :type Detail: list of ActionSummaryOverviewItem
        :param _VoucherPayAmount: Voucher payment amount, up to 8 decimal places.
        :type VoucherPayAmount: str
        :param _TotalCost: Total consumption, up to 8 decimal places.
        :type TotalCost: str
        """
        self._PayMode = None
        self._PayModeName = None
        self._OriginalCost = None
        self._Detail = None
        self._VoucherPayAmount = None
        self._TotalCost = None

    @property
    def PayMode(self):
        r"""Payment mode.
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def PayModeName(self):
        r"""Payment mode name.
        :rtype: str
        """
        return self._PayModeName

    @PayModeName.setter
    def PayModeName(self, PayModeName):
        self._PayModeName = PayModeName

    @property
    def OriginalCost(self):
        r"""Actual total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def Detail(self):
        r"""Bill details in each payment mode.
        :rtype: list of ActionSummaryOverviewItem
        """
        return self._Detail

    @Detail.setter
    def Detail(self, Detail):
        self._Detail = Detail

    @property
    def VoucherPayAmount(self):
        r"""Voucher payment amount, up to 8 decimal places.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def TotalCost(self):
        r"""Total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._PayMode = params.get("PayMode")
        self._PayModeName = params.get("PayModeName")
        self._OriginalCost = params.get("OriginalCost")
        if params.get("Detail") is not None:
            self._Detail = []
            for item in params.get("Detail"):
                obj = ActionSummaryOverviewItem()
                obj._deserialize(item)
                self._Detail.append(obj)
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PeriodItemDetail(AbstractModel):
    r"""Cost cycle entry info

    """

    def __init__(self):
        r"""
        :param _Period: <p>Date</p>
        :type Period: str
        :param _Cost: <p>Fee</p>
        :type Cost: str
        """
        self._Period = None
        self._Cost = None

    @property
    def Period(self):
        r"""<p>Date</p>
        :rtype: str
        """
        return self._Period

    @Period.setter
    def Period(self, Period):
        self._Period = Period

    @property
    def Cost(self):
        r"""<p>Fee</p>
        :rtype: str
        """
        return self._Cost

    @Cost.setter
    def Cost(self, Cost):
        self._Cost = Cost


    def _deserialize(self, params):
        self._Period = params.get("Period")
        self._Cost = params.get("Cost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PolicyProductList(AbstractModel):
    r"""Policy product list entity response parameters structure.

    """

    def __init__(self):
        r"""
        :param _PolicyCode:  Policy code.
        :type PolicyCode: str
        :param _ProductCode: The code of the ProductName field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :type ProductCode: str
        :param _ProductName: The ProductName field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :type ProductName: str
        :param _SubProductCode: The code of the SubProduct field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :type SubProductCode: str
        :param _SubProductName: The SubProduct field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :type SubProductName: str
        :param _ComponentTypeCode: The code of the ComponentType field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :type ComponentTypeCode: str
        :param _ComponentTypeName: The ComponentType field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :type ComponentTypeName: str
        :param _ComponentCode: The code of the Component field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :type ComponentCode: str
        :param _ComponentName: The Component field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :type ComponentName: str
        :param _StartDate: Policy effective time.
        :type StartDate: str
        :param _EndDate: Policy expiration time.
        :type EndDate: str
        """
        self._PolicyCode = None
        self._ProductCode = None
        self._ProductName = None
        self._SubProductCode = None
        self._SubProductName = None
        self._ComponentTypeCode = None
        self._ComponentTypeName = None
        self._ComponentCode = None
        self._ComponentName = None
        self._StartDate = None
        self._EndDate = None

    @property
    def PolicyCode(self):
        r""" Policy code.
        :rtype: str
        """
        return self._PolicyCode

    @PolicyCode.setter
    def PolicyCode(self, PolicyCode):
        self._PolicyCode = PolicyCode

    @property
    def ProductCode(self):
        r"""The code of the ProductName field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def ProductName(self):
        r"""The ProductName field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def SubProductCode(self):
        r"""The code of the SubProduct field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def SubProductName(self):
        r"""The SubProduct field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._SubProductName

    @SubProductName.setter
    def SubProductName(self, SubProductName):
        self._SubProductName = SubProductName

    @property
    def ComponentTypeCode(self):
        r"""The code of the ComponentType field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ComponentTypeCode

    @ComponentTypeCode.setter
    def ComponentTypeCode(self, ComponentTypeCode):
        self._ComponentTypeCode = ComponentTypeCode

    @property
    def ComponentTypeName(self):
        r"""The ComponentType field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ComponentTypeName

    @ComponentTypeName.setter
    def ComponentTypeName(self, ComponentTypeName):
        self._ComponentTypeName = ComponentTypeName

    @property
    def ComponentCode(self):
        r"""The code of the Component field in the  bill data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ComponentCode

    @ComponentCode.setter
    def ComponentCode(self, ComponentCode):
        self._ComponentCode = ComponentCode

    @property
    def ComponentName(self):
        r"""The Component field value in the billing data. If the return value is *, any item at this level is included in the policy product range.
        :rtype: str
        """
        return self._ComponentName

    @ComponentName.setter
    def ComponentName(self, ComponentName):
        self._ComponentName = ComponentName

    @property
    def StartDate(self):
        r"""Policy effective time.
        :rtype: str
        """
        return self._StartDate

    @StartDate.setter
    def StartDate(self, StartDate):
        self._StartDate = StartDate

    @property
    def EndDate(self):
        r"""Policy expiration time.
        :rtype: str
        """
        return self._EndDate

    @EndDate.setter
    def EndDate(self, EndDate):
        self._EndDate = EndDate


    def _deserialize(self, params):
        self._PolicyCode = params.get("PolicyCode")
        self._ProductCode = params.get("ProductCode")
        self._ProductName = params.get("ProductName")
        self._SubProductCode = params.get("SubProductCode")
        self._SubProductName = params.get("SubProductName")
        self._ComponentTypeCode = params.get("ComponentTypeCode")
        self._ComponentTypeName = params.get("ComponentTypeName")
        self._ComponentCode = params.get("ComponentCode")
        self._ComponentName = params.get("ComponentName")
        self._StartDate = params.get("StartDate")
        self._EndDate = params.get("EndDate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ProductInfo(AbstractModel):
    r"""

    """

    def __init__(self):
        r"""
        :param _Name: 
        :type Name: str
        :param _Value: 
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryAccountVerificationStatusRequest(AbstractModel):
    r"""QueryAccountVerificationStatus request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        """
        self._ClientUin = None

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryAccountVerificationStatusResponse(AbstractModel):
    r"""QueryAccountVerificationStatus response structure.

    """

    def __init__(self):
        r"""
        :param _AccountStatus: Account verification status
        :type AccountStatus: bool
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._AccountStatus = None
        self._RequestId = None

    @property
    def AccountStatus(self):
        r"""Account verification status
        :rtype: bool
        """
        return self._AccountStatus

    @AccountStatus.setter
    def AccountStatus(self, AccountStatus):
        self._AccountStatus = AccountStatus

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
        self._AccountStatus = params.get("AccountStatus")
        self._RequestId = params.get("RequestId")


class QueryCreditAllocationHistoryData(AbstractModel):
    r"""Returned information for querying the customer credit allocation records

    """

    def __init__(self):
        r"""
        :param _AllocatedTime: Allocation time
        :type AllocatedTime: str
        :param _Operator: Operator
        :type Operator: str
        :param _Credit: Allocated credit value
        :type Credit: float
        :param _AllocatedCredit: The allocated total credit
        :type AllocatedCredit: float
        :param _ClientCreditAfter: Available credits after allocation.
        :type ClientCreditAfter: float
        :param _Remark: Remark
        :type Remark: str
        """
        self._AllocatedTime = None
        self._Operator = None
        self._Credit = None
        self._AllocatedCredit = None
        self._ClientCreditAfter = None
        self._Remark = None

    @property
    def AllocatedTime(self):
        r"""Allocation time
        :rtype: str
        """
        return self._AllocatedTime

    @AllocatedTime.setter
    def AllocatedTime(self, AllocatedTime):
        self._AllocatedTime = AllocatedTime

    @property
    def Operator(self):
        r"""Operator
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

    @property
    def Credit(self):
        r"""Allocated credit value
        :rtype: float
        """
        return self._Credit

    @Credit.setter
    def Credit(self, Credit):
        self._Credit = Credit

    @property
    def AllocatedCredit(self):
        r"""The allocated total credit
        :rtype: float
        """
        return self._AllocatedCredit

    @AllocatedCredit.setter
    def AllocatedCredit(self, AllocatedCredit):
        self._AllocatedCredit = AllocatedCredit

    @property
    def ClientCreditAfter(self):
        r"""Available credits after allocation.
        :rtype: float
        """
        return self._ClientCreditAfter

    @ClientCreditAfter.setter
    def ClientCreditAfter(self, ClientCreditAfter):
        self._ClientCreditAfter = ClientCreditAfter

    @property
    def Remark(self):
        r"""Remark
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark


    def _deserialize(self, params):
        self._AllocatedTime = params.get("AllocatedTime")
        self._Operator = params.get("Operator")
        self._Credit = params.get("Credit")
        self._AllocatedCredit = params.get("AllocatedCredit")
        self._ClientCreditAfter = params.get("ClientCreditAfter")
        self._Remark = params.get("Remark")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCreditAllocationHistoryRequest(AbstractModel):
    r"""QueryCreditAllocationHistory request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        :param _Page: Page number
        :type Page: int
        :param _PageSize: Number of data entries per page
        :type PageSize: int
        """
        self._ClientUin = None
        self._Page = None
        self._PageSize = None

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Page(self):
        r"""Page number
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of data entries per page
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCreditAllocationHistoryResponse(AbstractModel):
    r"""QueryCreditAllocationHistory response structure.

    """

    def __init__(self):
        r"""
        :param _Total: Total number of historical records.
        :type Total: int
        :param _History: Detailed list of historical information.
        :type History: list of QueryCreditAllocationHistoryData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Total = None
        self._History = None
        self._RequestId = None

    @property
    def Total(self):
        r"""Total number of historical records.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def History(self):
        r"""Detailed list of historical information.
        :rtype: list of QueryCreditAllocationHistoryData
        """
        return self._History

    @History.setter
    def History(self, History):
        self._History = History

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
        self._Total = params.get("Total")
        if params.get("History") is not None:
            self._History = []
            for item in params.get("History"):
                obj = QueryCreditAllocationHistoryData()
                obj._deserialize(item)
                self._History.append(obj)
        self._RequestId = params.get("RequestId")


class QueryCreditByUinListRequest(AbstractModel):
    r"""QueryCreditByUinList request structure.

    """

    def __init__(self):
        r"""
        :param _UinList: List of user. Array length value: 1-50.
        :type UinList: list of int non-negative
        """
        self._UinList = None

    @property
    def UinList(self):
        r"""List of user. Array length value: 1-50.
        :rtype: list of int non-negative
        """
        return self._UinList

    @UinList.setter
    def UinList(self, UinList):
        self._UinList = UinList


    def _deserialize(self, params):
        self._UinList = params.get("UinList")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCreditByUinListResponse(AbstractModel):
    r"""QueryCreditByUinList response structure.

    """

    def __init__(self):
        r"""
        :param _Data: User information list
        :type Data: list of QueryDirectCustomersCreditData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""User information list
        :rtype: list of QueryDirectCustomersCreditData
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
                obj = QueryDirectCustomersCreditData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QueryCustomerBillingQuotaData(AbstractModel):
    r"""Sub-customer credit balance data

    """

    def __init__(self):
        r"""
        :param _TotalCredit: Total credit limit (unit: usd), accurate down to two decimal places.
        :type TotalCredit: float
        :param _RemainingCredit: Remaining credit limit (unit: usd), accurate down to two decimal places.
        :type RemainingCredit: float
        :param _RemainingVoucher: Remaining total voucher amount (unit: usd), accurate down to two decimal places.
        :type RemainingVoucher: float
        :param _Force: Forced status.
Note: this field may return null, indicating that no valid values can be obtained.
        :type Force: int
        :param _PrepayFrozen: Prepaid frozen amount.
        :type PrepayFrozen: float
        :param _PostpayFrozen: Postpaid frozen amount.
        :type PostpayFrozen: float
        """
        self._TotalCredit = None
        self._RemainingCredit = None
        self._RemainingVoucher = None
        self._Force = None
        self._PrepayFrozen = None
        self._PostpayFrozen = None

    @property
    def TotalCredit(self):
        r"""Total credit limit (unit: usd), accurate down to two decimal places.
        :rtype: float
        """
        return self._TotalCredit

    @TotalCredit.setter
    def TotalCredit(self, TotalCredit):
        self._TotalCredit = TotalCredit

    @property
    def RemainingCredit(self):
        r"""Remaining credit limit (unit: usd), accurate down to two decimal places.
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

    @property
    def RemainingVoucher(self):
        r"""Remaining total voucher amount (unit: usd), accurate down to two decimal places.
        :rtype: float
        """
        return self._RemainingVoucher

    @RemainingVoucher.setter
    def RemainingVoucher(self, RemainingVoucher):
        self._RemainingVoucher = RemainingVoucher

    @property
    def Force(self):
        r"""Forced status.
Note: this field may return null, indicating that no valid values can be obtained.
        :rtype: int
        """
        return self._Force

    @Force.setter
    def Force(self, Force):
        self._Force = Force

    @property
    def PrepayFrozen(self):
        r"""Prepaid frozen amount.
        :rtype: float
        """
        return self._PrepayFrozen

    @PrepayFrozen.setter
    def PrepayFrozen(self, PrepayFrozen):
        self._PrepayFrozen = PrepayFrozen

    @property
    def PostpayFrozen(self):
        r"""Postpaid frozen amount.
        :rtype: float
        """
        return self._PostpayFrozen

    @PostpayFrozen.setter
    def PostpayFrozen(self, PostpayFrozen):
        self._PostpayFrozen = PostpayFrozen


    def _deserialize(self, params):
        self._TotalCredit = params.get("TotalCredit")
        self._RemainingCredit = params.get("RemainingCredit")
        self._RemainingVoucher = params.get("RemainingVoucher")
        self._Force = params.get("Force")
        self._PrepayFrozen = params.get("PrepayFrozen")
        self._PostpayFrozen = params.get("PostpayFrozen")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCustomerBillingQuotaRequest(AbstractModel):
    r"""QueryCustomerBillingQuota request structure.

    """

    def __init__(self):
        r"""
        :param _EventId: Event id, used to tag the request event, usually a random number.
        :type EventId: int
        :param _ComponentName: Source of the request.
        :type ComponentName: str
        """
        self._EventId = None
        self._ComponentName = None

    @property
    def EventId(self):
        warnings.warn("parameter `EventId` is deprecated", DeprecationWarning) 

        r"""Event id, used to tag the request event, usually a random number.
        :rtype: int
        """
        return self._EventId

    @EventId.setter
    def EventId(self, EventId):
        warnings.warn("parameter `EventId` is deprecated", DeprecationWarning) 

        self._EventId = EventId

    @property
    def ComponentName(self):
        warnings.warn("parameter `ComponentName` is deprecated", DeprecationWarning) 

        r"""Source of the request.
        :rtype: str
        """
        return self._ComponentName

    @ComponentName.setter
    def ComponentName(self, ComponentName):
        warnings.warn("parameter `ComponentName` is deprecated", DeprecationWarning) 

        self._ComponentName = ComponentName


    def _deserialize(self, params):
        self._EventId = params.get("EventId")
        self._ComponentName = params.get("ComponentName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCustomerBillingQuotaResponse(AbstractModel):
    r"""QueryCustomerBillingQuota response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Limit data.
        :type Data: :class:`tencentcloud.intlpartnersmgt.v20220928.models.QueryCustomerBillingQuotaData`
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Limit data.
        :rtype: :class:`tencentcloud.intlpartnersmgt.v20220928.models.QueryCustomerBillingQuotaData`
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
            self._Data = QueryCustomerBillingQuotaData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class QueryCustomersCreditData(AbstractModel):
    r"""Complex type of output parameters for querying customer's credit

    """

    def __init__(self):
        r"""
        :param _Name: Name
        :type Name: str
        :param _Type: Type
        :type Type: str
        :param _Mobile: Mobile number
        :type Mobile: str
        :param _Email: Email
        :type Email: str
        :param _Arrears: Overdue payment flag
        :type Arrears: str
        :param _AssociationTime: Binding time
        :type AssociationTime: str
        :param _RecentExpiry: Expiration time
        :type RecentExpiry: str
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        :param _Credit: Credit allocated to a customer
        :type Credit: float
        :param _RemainingCredit: The remaining credit of a customer
        :type RemainingCredit: float
        :param _IdentifyType: `0`: Identity not verified; `1`: Individual identity verified; `2`: Enterprise identity verified.
        :type IdentifyType: int
        :param _Remark: Customer remarks
        :type Remark: str
        :param _Force: Forced status
        :type Force: int
        """
        self._Name = None
        self._Type = None
        self._Mobile = None
        self._Email = None
        self._Arrears = None
        self._AssociationTime = None
        self._RecentExpiry = None
        self._ClientUin = None
        self._Credit = None
        self._RemainingCredit = None
        self._IdentifyType = None
        self._Remark = None
        self._Force = None

    @property
    def Name(self):
        r"""Name
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""Type
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Mobile(self):
        r"""Mobile number
        :rtype: str
        """
        return self._Mobile

    @Mobile.setter
    def Mobile(self, Mobile):
        self._Mobile = Mobile

    @property
    def Email(self):
        r"""Email
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def Arrears(self):
        r"""Overdue payment flag
        :rtype: str
        """
        return self._Arrears

    @Arrears.setter
    def Arrears(self, Arrears):
        self._Arrears = Arrears

    @property
    def AssociationTime(self):
        r"""Binding time
        :rtype: str
        """
        return self._AssociationTime

    @AssociationTime.setter
    def AssociationTime(self, AssociationTime):
        self._AssociationTime = AssociationTime

    @property
    def RecentExpiry(self):
        r"""Expiration time
        :rtype: str
        """
        return self._RecentExpiry

    @RecentExpiry.setter
    def RecentExpiry(self, RecentExpiry):
        self._RecentExpiry = RecentExpiry

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Credit(self):
        r"""Credit allocated to a customer
        :rtype: float
        """
        return self._Credit

    @Credit.setter
    def Credit(self, Credit):
        self._Credit = Credit

    @property
    def RemainingCredit(self):
        r"""The remaining credit of a customer
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

    @property
    def IdentifyType(self):
        r"""`0`: Identity not verified; `1`: Individual identity verified; `2`: Enterprise identity verified.
        :rtype: int
        """
        return self._IdentifyType

    @IdentifyType.setter
    def IdentifyType(self, IdentifyType):
        self._IdentifyType = IdentifyType

    @property
    def Remark(self):
        r"""Customer remarks
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Force(self):
        r"""Forced status
        :rtype: int
        """
        return self._Force

    @Force.setter
    def Force(self, Force):
        self._Force = Force


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Mobile = params.get("Mobile")
        self._Email = params.get("Email")
        self._Arrears = params.get("Arrears")
        self._AssociationTime = params.get("AssociationTime")
        self._RecentExpiry = params.get("RecentExpiry")
        self._ClientUin = params.get("ClientUin")
        self._Credit = params.get("Credit")
        self._RemainingCredit = params.get("RemainingCredit")
        self._IdentifyType = params.get("IdentifyType")
        self._Remark = params.get("Remark")
        self._Force = params.get("Force")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCustomersCreditRequest(AbstractModel):
    r"""QueryCustomersCredit request structure.

    """

    def __init__(self):
        r"""
        :param _FilterType: Search condition type. You can only search by ClientUin, Name, Remark, or Email.
        :type FilterType: str
        :param _Filter: Search condition
        :type Filter: str
        :param _Page: A pagination parameter that specifies the current page number, with a value starting from 1.
        :type Page: int
        :param _PageSize: A pagination parameter that specifies the number of entries per page.
        :type PageSize: int
        :param _Order: A sort parameter that specifies the sort order. Valid values: `desc` (descending order), or `asc` (ascending order) based on `AssociationTime`. The value will be `desc` if left empty.
        :type Order: str
        """
        self._FilterType = None
        self._Filter = None
        self._Page = None
        self._PageSize = None
        self._Order = None

    @property
    def FilterType(self):
        r"""Search condition type. You can only search by ClientUin, Name, Remark, or Email.
        :rtype: str
        """
        return self._FilterType

    @FilterType.setter
    def FilterType(self, FilterType):
        self._FilterType = FilterType

    @property
    def Filter(self):
        r"""Search condition
        :rtype: str
        """
        return self._Filter

    @Filter.setter
    def Filter(self, Filter):
        self._Filter = Filter

    @property
    def Page(self):
        r"""A pagination parameter that specifies the current page number, with a value starting from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""A pagination parameter that specifies the number of entries per page.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Order(self):
        r"""A sort parameter that specifies the sort order. Valid values: `desc` (descending order), or `asc` (ascending order) based on `AssociationTime`. The value will be `desc` if left empty.
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order


    def _deserialize(self, params):
        self._FilterType = params.get("FilterType")
        self._Filter = params.get("Filter")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._Order = params.get("Order")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryCustomersCreditResponse(AbstractModel):
    r"""QueryCustomersCredit response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Queries the list of customers.
        :type Data: list of QueryCustomersCreditData
        :param _Total: Number of customers
        :type Total: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._Total = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Queries the list of customers.
        :rtype: list of QueryCustomersCreditData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Total(self):
        r"""Number of customers
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
                obj = QueryCustomersCreditData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class QueryDirectCustomersCreditData(AbstractModel):
    r"""The credit information of direct customers

    """

    def __init__(self):
        r"""
        :param _Uin: User UIN
        :type Uin: int
        :param _TotalCredit: Total credit
        :type TotalCredit: float
        :param _RemainingCredit: Remaining credit
        :type RemainingCredit: float
        """
        self._Uin = None
        self._TotalCredit = None
        self._RemainingCredit = None

    @property
    def Uin(self):
        r"""User UIN
        :rtype: int
        """
        return self._Uin

    @Uin.setter
    def Uin(self, Uin):
        self._Uin = Uin

    @property
    def TotalCredit(self):
        r"""Total credit
        :rtype: float
        """
        return self._TotalCredit

    @TotalCredit.setter
    def TotalCredit(self, TotalCredit):
        self._TotalCredit = TotalCredit

    @property
    def RemainingCredit(self):
        r"""Remaining credit
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit


    def _deserialize(self, params):
        self._Uin = params.get("Uin")
        self._TotalCredit = params.get("TotalCredit")
        self._RemainingCredit = params.get("RemainingCredit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryDirectCustomersCreditRequest(AbstractModel):
    r"""QueryDirectCustomersCredit request structure.

    """


class QueryDirectCustomersCreditResponse(AbstractModel):
    r"""QueryDirectCustomersCredit response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Direct customer information list
        :type Data: list of QueryDirectCustomersCreditData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Direct customer information list
        :rtype: list of QueryDirectCustomersCreditData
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
                obj = QueryDirectCustomersCreditData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QueryInvitationInfoData(AbstractModel):
    r"""Invitation link information.

    """

    def __init__(self):
        r"""
        :param _InvitationToken: Invitation link token.
        :type InvitationToken: str
        :param _CreateTime: Creation time of the invitation link.
        :type CreateTime: str
        :param _Status: Invite link status.
1: Unused.
2: Used.
        :type Status: int
        :param _UseTime: Indicates the usage time of the invitation link.
        :type UseTime: str
        :param _ClientUin: Customer uin.
        :type ClientUin: int
        :param _ClientMail: Customer mailbox.
        :type ClientMail: str
        :param _ClientType: Customer type.
1: Second-Level reseller.
2: Sub-Customer.
        :type ClientType: int
        :param _BindTime: The binding time of the customer.
        :type BindTime: str
        """
        self._InvitationToken = None
        self._CreateTime = None
        self._Status = None
        self._UseTime = None
        self._ClientUin = None
        self._ClientMail = None
        self._ClientType = None
        self._BindTime = None

    @property
    def InvitationToken(self):
        r"""Invitation link token.
        :rtype: str
        """
        return self._InvitationToken

    @InvitationToken.setter
    def InvitationToken(self, InvitationToken):
        self._InvitationToken = InvitationToken

    @property
    def CreateTime(self):
        r"""Creation time of the invitation link.
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def Status(self):
        r"""Invite link status.
1: Unused.
2: Used.
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def UseTime(self):
        r"""Indicates the usage time of the invitation link.
        :rtype: str
        """
        return self._UseTime

    @UseTime.setter
    def UseTime(self, UseTime):
        self._UseTime = UseTime

    @property
    def ClientUin(self):
        r"""Customer uin.
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def ClientMail(self):
        r"""Customer mailbox.
        :rtype: str
        """
        return self._ClientMail

    @ClientMail.setter
    def ClientMail(self, ClientMail):
        self._ClientMail = ClientMail

    @property
    def ClientType(self):
        r"""Customer type.
1: Second-Level reseller.
2: Sub-Customer.
        :rtype: int
        """
        return self._ClientType

    @ClientType.setter
    def ClientType(self, ClientType):
        self._ClientType = ClientType

    @property
    def BindTime(self):
        r"""The binding time of the customer.
        :rtype: str
        """
        return self._BindTime

    @BindTime.setter
    def BindTime(self, BindTime):
        self._BindTime = BindTime


    def _deserialize(self, params):
        self._InvitationToken = params.get("InvitationToken")
        self._CreateTime = params.get("CreateTime")
        self._Status = params.get("Status")
        self._UseTime = params.get("UseTime")
        self._ClientUin = params.get("ClientUin")
        self._ClientMail = params.get("ClientMail")
        self._ClientType = params.get("ClientType")
        self._BindTime = params.get("BindTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryInvitationInfoRequest(AbstractModel):
    r"""QueryInvitationInfo request structure.

    """

    def __init__(self):
        r"""
        :param _InvitationToken: Invite token. array member quantity value: [1, 100].
        :type InvitationToken: list of str
        """
        self._InvitationToken = None

    @property
    def InvitationToken(self):
        r"""Invite token. array member quantity value: [1, 100].
        :rtype: list of str
        """
        return self._InvitationToken

    @InvitationToken.setter
    def InvitationToken(self, InvitationToken):
        self._InvitationToken = InvitationToken


    def _deserialize(self, params):
        self._InvitationToken = params.get("InvitationToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryInvitationInfoResponse(AbstractModel):
    r"""QueryInvitationInfo response structure.

    """

    def __init__(self):
        r"""
        :param _InvitationInfo: Invitation link information.
        :type InvitationInfo: list of QueryInvitationInfoData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._InvitationInfo = None
        self._RequestId = None

    @property
    def InvitationInfo(self):
        r"""Invitation link information.
        :rtype: list of QueryInvitationInfoData
        """
        return self._InvitationInfo

    @InvitationInfo.setter
    def InvitationInfo(self, InvitationInfo):
        self._InvitationInfo = InvitationInfo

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
        if params.get("InvitationInfo") is not None:
            self._InvitationInfo = []
            for item in params.get("InvitationInfo"):
                obj = QueryInvitationInfoData()
                obj._deserialize(item)
                self._InvitationInfo.append(obj)
        self._RequestId = params.get("RequestId")


class QueryPartnerCreditRequest(AbstractModel):
    r"""QueryPartnerCredit request structure.

    """


class QueryPartnerCreditResponse(AbstractModel):
    r"""QueryPartnerCredit response structure.

    """

    def __init__(self):
        r"""
        :param _AllocatedCredit: Allocated credit
        :type AllocatedCredit: float
        :param _TotalCredit: Total credit
        :type TotalCredit: float
        :param _RemainingCredit: Remaining credit
        :type RemainingCredit: float
        :param _CustomerTotalCredit: Allocated quota for the client
        :type CustomerTotalCredit: float
        :param _CustomerRemainingCredit: Remaining quota for the client
        :type CustomerRemainingCredit: float
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._AllocatedCredit = None
        self._TotalCredit = None
        self._RemainingCredit = None
        self._CustomerTotalCredit = None
        self._CustomerRemainingCredit = None
        self._RequestId = None

    @property
    def AllocatedCredit(self):
        r"""Allocated credit
        :rtype: float
        """
        return self._AllocatedCredit

    @AllocatedCredit.setter
    def AllocatedCredit(self, AllocatedCredit):
        self._AllocatedCredit = AllocatedCredit

    @property
    def TotalCredit(self):
        r"""Total credit
        :rtype: float
        """
        return self._TotalCredit

    @TotalCredit.setter
    def TotalCredit(self, TotalCredit):
        self._TotalCredit = TotalCredit

    @property
    def RemainingCredit(self):
        r"""Remaining credit
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

    @property
    def CustomerTotalCredit(self):
        r"""Allocated quota for the client
        :rtype: float
        """
        return self._CustomerTotalCredit

    @CustomerTotalCredit.setter
    def CustomerTotalCredit(self, CustomerTotalCredit):
        self._CustomerTotalCredit = CustomerTotalCredit

    @property
    def CustomerRemainingCredit(self):
        r"""Remaining quota for the client
        :rtype: float
        """
        return self._CustomerRemainingCredit

    @CustomerRemainingCredit.setter
    def CustomerRemainingCredit(self, CustomerRemainingCredit):
        self._CustomerRemainingCredit = CustomerRemainingCredit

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
        self._AllocatedCredit = params.get("AllocatedCredit")
        self._TotalCredit = params.get("TotalCredit")
        self._RemainingCredit = params.get("RemainingCredit")
        self._CustomerTotalCredit = params.get("CustomerTotalCredit")
        self._CustomerRemainingCredit = params.get("CustomerRemainingCredit")
        self._RequestId = params.get("RequestId")


class QueryPendingClientsV2Request(AbstractModel):
    r"""QueryPendingClientsV2 request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number, starting from 1.
        :type Page: int
        :param _PageSize: Quantity. page size [1-100].
        :type PageSize: int
        """
        self._Page = None
        self._PageSize = None

    @property
    def Page(self):
        r"""Page number, starting from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Quantity. page size [1-100].
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryPendingClientsV2Response(AbstractModel):
    r"""QueryPendingClientsV2 response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Details of customers in application.
        :type Data: list of QueryPendingCustomersItem
        :param _Total: Total number of customers in application.
        :type Total: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._Total = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Details of customers in application.
        :rtype: list of QueryPendingCustomersItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Total(self):
        r"""Total number of customers in application.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
                obj = QueryPendingCustomersItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class QueryPendingCustomersItem(AbstractModel):
    r"""Pending review sub-customer

    """

    def __init__(self):
        r"""
        :param _ApplyTime: Application time.
        :type ApplyTime: str
        :param _ClientUin: Sub-Account uin.
        :type ClientUin: int
        :param _Email: Email.
        :type Email: str
        :param _Mobile: Mobile number.
        :type Mobile: str
        :param _Name: Name.
        :type Name: str
        :param _Status: Approval status.
        :type Status: str
        :param _Type: Sub-Customer type.
        :type Type: str
        """
        self._ApplyTime = None
        self._ClientUin = None
        self._Email = None
        self._Mobile = None
        self._Name = None
        self._Status = None
        self._Type = None

    @property
    def ApplyTime(self):
        r"""Application time.
        :rtype: str
        """
        return self._ApplyTime

    @ApplyTime.setter
    def ApplyTime(self, ApplyTime):
        self._ApplyTime = ApplyTime

    @property
    def ClientUin(self):
        r"""Sub-Account uin.
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def Email(self):
        r"""Email.
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def Mobile(self):
        r"""Mobile number.
        :rtype: str
        """
        return self._Mobile

    @Mobile.setter
    def Mobile(self, Mobile):
        self._Mobile = Mobile

    @property
    def Name(self):
        r"""Name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""Approval status.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Type(self):
        r"""Sub-Customer type.
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type


    def _deserialize(self, params):
        self._ApplyTime = params.get("ApplyTime")
        self._ClientUin = params.get("ClientUin")
        self._Email = params.get("Email")
        self._Mobile = params.get("Mobile")
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._Type = params.get("Type")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryPendingSubAgentsV2Request(AbstractModel):
    r"""QueryPendingSubAgentsV2 request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number. starts from 1.
        :type Page: int
        :param _PageSize: Specifies the number of items per page. value range: supports up to 100.
        :type PageSize: int
        """
        self._Page = None
        self._PageSize = None

    @property
    def Page(self):
        r"""Page number. starts from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Specifies the number of items per page. value range: supports up to 100.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryPendingSubAgentsV2Response(AbstractModel):
    r"""QueryPendingSubAgentsV2 response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Application in progress second-level reseller information.
        :type Data: list of QueryPendingSubAgentsV2ResponseData
        :param _Total: Number of second-level resellers in application.
        :type Total: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._Total = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Application in progress second-level reseller information.
        :rtype: list of QueryPendingSubAgentsV2ResponseData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def Total(self):
        r"""Number of second-level resellers in application.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
                obj = QueryPendingSubAgentsV2ResponseData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class QueryPendingSubAgentsV2ResponseData(AbstractModel):
    r"""Information of second-level reseller application in progress.

    """

    def __init__(self):
        r"""
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _Name: Name
        :type Name: str
        :param _Mobile: Mobile number.
        :type Mobile: str
        :param _Email: Specifies the mailbox.
        :type Email: str
        :param _ApplyTime: Application time
        :type ApplyTime: str
        :param _Status: Approval status

{Reviewing: pending review}.
        :type Status: str
        :param _MaterialUrl: Application material.
        :type MaterialUrl: str
        :param _AuthState: Identity verification status -1: file not uploaded 0: pending review 1: under review; 2: review error; 3: approved.
        :type AuthState: int
        """
        self._SubAgentUin = None
        self._Name = None
        self._Mobile = None
        self._Email = None
        self._ApplyTime = None
        self._Status = None
        self._MaterialUrl = None
        self._AuthState = None

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def Name(self):
        r"""Name
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Mobile(self):
        r"""Mobile number.
        :rtype: str
        """
        return self._Mobile

    @Mobile.setter
    def Mobile(self, Mobile):
        self._Mobile = Mobile

    @property
    def Email(self):
        r"""Specifies the mailbox.
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def ApplyTime(self):
        r"""Application time
        :rtype: str
        """
        return self._ApplyTime

    @ApplyTime.setter
    def ApplyTime(self, ApplyTime):
        self._ApplyTime = ApplyTime

    @property
    def Status(self):
        r"""Approval status

{Reviewing: pending review}.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def MaterialUrl(self):
        r"""Application material.
        :rtype: str
        """
        return self._MaterialUrl

    @MaterialUrl.setter
    def MaterialUrl(self, MaterialUrl):
        self._MaterialUrl = MaterialUrl

    @property
    def AuthState(self):
        r"""Identity verification status -1: file not uploaded 0: pending review 1: under review; 2: review error; 3: approved.
        :rtype: int
        """
        return self._AuthState

    @AuthState.setter
    def AuthState(self, AuthState):
        self._AuthState = AuthState


    def _deserialize(self, params):
        self._SubAgentUin = params.get("SubAgentUin")
        self._Name = params.get("Name")
        self._Mobile = params.get("Mobile")
        self._Email = params.get("Email")
        self._ApplyTime = params.get("ApplyTime")
        self._Status = params.get("Status")
        self._MaterialUrl = params.get("MaterialUrl")
        self._AuthState = params.get("AuthState")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryPolicyProductListByCodeRequest(AbstractModel):
    r"""QueryPolicyProductListByCode request structure.

    """

    def __init__(self):
        r"""
        :param _PolicyCode: Policy code.
        :type PolicyCode: str
        :param _ProductCode: The code of the ProductName field in the  bill data.
        :type ProductCode: str
        :param _ProductName: The ProductName field value in the billing data.
        :type ProductName: str
        :param _SubProductCode: The code of the SubProductName field in the  bill data.
        :type SubProductCode: str
        :param _SubProductName: The SubProductName field value in the billing data.
        :type SubProductName: str
        :param _Page: Page parameter: current page number. The minimum value is 1.
        :type Page: int
        :param _PageSize: Page parameter: Indicates the number of entries per page. Value range: [1, 200], default is 200.
        :type PageSize: int
        """
        self._PolicyCode = None
        self._ProductCode = None
        self._ProductName = None
        self._SubProductCode = None
        self._SubProductName = None
        self._Page = None
        self._PageSize = None

    @property
    def PolicyCode(self):
        r"""Policy code.
        :rtype: str
        """
        return self._PolicyCode

    @PolicyCode.setter
    def PolicyCode(self, PolicyCode):
        self._PolicyCode = PolicyCode

    @property
    def ProductCode(self):
        r"""The code of the ProductName field in the  bill data.
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def ProductName(self):
        r"""The ProductName field value in the billing data.
        :rtype: str
        """
        return self._ProductName

    @ProductName.setter
    def ProductName(self, ProductName):
        self._ProductName = ProductName

    @property
    def SubProductCode(self):
        r"""The code of the SubProductName field in the  bill data.
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def SubProductName(self):
        r"""The SubProductName field value in the billing data.
        :rtype: str
        """
        return self._SubProductName

    @SubProductName.setter
    def SubProductName(self, SubProductName):
        self._SubProductName = SubProductName

    @property
    def Page(self):
        r"""Page parameter: current page number. The minimum value is 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Page parameter: Indicates the number of entries per page. Value range: [1, 200], default is 200.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._PolicyCode = params.get("PolicyCode")
        self._ProductCode = params.get("ProductCode")
        self._ProductName = params.get("ProductName")
        self._SubProductCode = params.get("SubProductCode")
        self._SubProductName = params.get("SubProductName")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryPolicyProductListByCodeResponse(AbstractModel):
    r"""QueryPolicyProductListByCode response structure.

    """

    def __init__(self):
        r"""
        :param _ProductList: policy product list.
        :type ProductList: list of PolicyProductList
        :param _Total: Total number of data entries
        :type Total: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._ProductList = None
        self._Total = None
        self._RequestId = None

    @property
    def ProductList(self):
        r"""policy product list.
        :rtype: list of PolicyProductList
        """
        return self._ProductList

    @ProductList.setter
    def ProductList(self, ProductList):
        self._ProductList = ProductList

    @property
    def Total(self):
        r"""Total number of data entries
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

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
        if params.get("ProductList") is not None:
            self._ProductList = []
            for item in params.get("ProductList"):
                obj = PolicyProductList()
                obj._deserialize(item)
                self._ProductList.append(obj)
        self._Total = params.get("Total")
        self._RequestId = params.get("RequestId")


class QuerySubAgentsDetailV2Request(AbstractModel):
    r"""QuerySubAgentsDetailV2 request structure.

    """

    def __init__(self):
        r"""
        :param _Page: Page number. starts from 1.
        :type Page: int
        :param _PageSize: Number of items per page. supports up to 100.
        :type PageSize: int
        :param _FilterType: Filter criteria, support the following filter parameters.
Note: Email, SubAgentUin, and ClientUin only support exact search. other conditions support fuzzy retrieval.The following are the definitions of filtering  items:

Name: specifies second-level reseller name.
SubAgentUin: specifies the uin of the second-level reseller.
Remark: specifies remark.
Mobile: specifies the mobile number.
Email: specifies email address.
ClientUin: specifies the Indirect customer uin.
        :type FilterType: str
        :param _Filter: Filter value
        :type Filter: str
        :param _Order: Sorting method. sorts by binding time in ascending or descending order. defaults to descending order if not specified.
Desc: descending order.
acs: ascending.
        :type Order: str
        """
        self._Page = None
        self._PageSize = None
        self._FilterType = None
        self._Filter = None
        self._Order = None

    @property
    def Page(self):
        r"""Page number. starts from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Number of items per page. supports up to 100.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def FilterType(self):
        r"""Filter criteria, support the following filter parameters.
Note: Email, SubAgentUin, and ClientUin only support exact search. other conditions support fuzzy retrieval.The following are the definitions of filtering  items:

Name: specifies second-level reseller name.
SubAgentUin: specifies the uin of the second-level reseller.
Remark: specifies remark.
Mobile: specifies the mobile number.
Email: specifies email address.
ClientUin: specifies the Indirect customer uin.
        :rtype: str
        """
        return self._FilterType

    @FilterType.setter
    def FilterType(self, FilterType):
        self._FilterType = FilterType

    @property
    def Filter(self):
        r"""Filter value
        :rtype: str
        """
        return self._Filter

    @Filter.setter
    def Filter(self, Filter):
        self._Filter = Filter

    @property
    def Order(self):
        r"""Sorting method. sorts by binding time in ascending or descending order. defaults to descending order if not specified.
Desc: descending order.
acs: ascending.
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order


    def _deserialize(self, params):
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        self._FilterType = params.get("FilterType")
        self._Filter = params.get("Filter")
        self._Order = params.get("Order")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QuerySubAgentsDetailV2Response(AbstractModel):
    r"""QuerySubAgentsDetailV2 response structure.

    """

    def __init__(self):
        r"""
        :param _Total: Number of second-level resellers.
        :type Total: int
        :param _Data: Second-Level reseller information.
        :type Data: list of QuerySubAgentsDetailV2ResponseData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Total = None
        self._Data = None
        self._RequestId = None

    @property
    def Total(self):
        r"""Number of second-level resellers.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Data(self):
        r"""Second-Level reseller information.
        :rtype: list of QuerySubAgentsDetailV2ResponseData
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
        self._Total = params.get("Total")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = QuerySubAgentsDetailV2ResponseData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QuerySubAgentsDetailV2ResponseData(AbstractModel):
    r"""Second-Level reseller information.

    """

    def __init__(self):
        r"""
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _Name: Name
        :type Name: str
        :param _Remark: Remarks
        :type Remark: str
        :param _Mobile: Mobile number.
        :type Mobile: str
        :param _Email: Specifies the mailbox.
        :type Email: str
        :param _CountOfCustomers: Number of secondary dealer sub-customers.
        :type CountOfCustomers: int
        :param _BindTime: Binding time.
        :type BindTime: str
        :param _Credit: Credit limit pool of second-level reseller.
        :type Credit: float
        :param _RemainingCredit: Value pool of unconsumed credit limit for second-level reseller.
        :type RemainingCredit: float
        :param _Voucher: Cash coupon quota pool for second-level reseller.
        :type Voucher: float
        :param _RemainingVoucher: Balance of cash coupon quota pool for second-level reseller.
        :type RemainingVoucher: float
        """
        self._SubAgentUin = None
        self._Name = None
        self._Remark = None
        self._Mobile = None
        self._Email = None
        self._CountOfCustomers = None
        self._BindTime = None
        self._Credit = None
        self._RemainingCredit = None
        self._Voucher = None
        self._RemainingVoucher = None

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def Name(self):
        r"""Name
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Remark(self):
        r"""Remarks
        :rtype: str
        """
        return self._Remark

    @Remark.setter
    def Remark(self, Remark):
        self._Remark = Remark

    @property
    def Mobile(self):
        r"""Mobile number.
        :rtype: str
        """
        return self._Mobile

    @Mobile.setter
    def Mobile(self, Mobile):
        self._Mobile = Mobile

    @property
    def Email(self):
        r"""Specifies the mailbox.
        :rtype: str
        """
        return self._Email

    @Email.setter
    def Email(self, Email):
        self._Email = Email

    @property
    def CountOfCustomers(self):
        r"""Number of secondary dealer sub-customers.
        :rtype: int
        """
        return self._CountOfCustomers

    @CountOfCustomers.setter
    def CountOfCustomers(self, CountOfCustomers):
        self._CountOfCustomers = CountOfCustomers

    @property
    def BindTime(self):
        r"""Binding time.
        :rtype: str
        """
        return self._BindTime

    @BindTime.setter
    def BindTime(self, BindTime):
        self._BindTime = BindTime

    @property
    def Credit(self):
        r"""Credit limit pool of second-level reseller.
        :rtype: float
        """
        return self._Credit

    @Credit.setter
    def Credit(self, Credit):
        self._Credit = Credit

    @property
    def RemainingCredit(self):
        r"""Value pool of unconsumed credit limit for second-level reseller.
        :rtype: float
        """
        return self._RemainingCredit

    @RemainingCredit.setter
    def RemainingCredit(self, RemainingCredit):
        self._RemainingCredit = RemainingCredit

    @property
    def Voucher(self):
        r"""Cash coupon quota pool for second-level reseller.
        :rtype: float
        """
        return self._Voucher

    @Voucher.setter
    def Voucher(self, Voucher):
        self._Voucher = Voucher

    @property
    def RemainingVoucher(self):
        r"""Balance of cash coupon quota pool for second-level reseller.
        :rtype: float
        """
        return self._RemainingVoucher

    @RemainingVoucher.setter
    def RemainingVoucher(self, RemainingVoucher):
        self._RemainingVoucher = RemainingVoucher


    def _deserialize(self, params):
        self._SubAgentUin = params.get("SubAgentUin")
        self._Name = params.get("Name")
        self._Remark = params.get("Remark")
        self._Mobile = params.get("Mobile")
        self._Email = params.get("Email")
        self._CountOfCustomers = params.get("CountOfCustomers")
        self._BindTime = params.get("BindTime")
        self._Credit = params.get("Credit")
        self._RemainingCredit = params.get("RemainingCredit")
        self._Voucher = params.get("Voucher")
        self._RemainingVoucher = params.get("RemainingVoucher")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryT1IndirectCustomersDetailRequest(AbstractModel):
    r"""QueryT1IndirectCustomersDetail request structure.

    """

    def __init__(self):
        r"""
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _Page: Pagination parameter: current page number. it starts from 1.
        :type Page: int
        :param _PageSize: Pagination parameter, indicates the number of entries per page. supports [1, 100] data entries per request.
        :type PageSize: int
        """
        self._SubAgentUin = None
        self._Page = None
        self._PageSize = None

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def Page(self):
        r"""Pagination parameter: current page number. it starts from 1.
        :rtype: int
        """
        return self._Page

    @Page.setter
    def Page(self, Page):
        self._Page = Page

    @property
    def PageSize(self):
        r"""Pagination parameter, indicates the number of entries per page. supports [1, 100] data entries per request.
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._SubAgentUin = params.get("SubAgentUin")
        self._Page = params.get("Page")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryT1IndirectCustomersDetailResponse(AbstractModel):
    r"""QueryT1IndirectCustomersDetail response structure.

    """

    def __init__(self):
        r"""
        :param _Total: The number of indirect sub-customers of a distributor.
        :type Total: int
        :param _SubAgentUin: Second-level reseller UIN.
        :type SubAgentUin: int
        :param _SubAgentName: Second-Level reseller name.
        :type SubAgentName: str
        :param _Data: Indirect sub-customer information.
        :type Data: list of QueryT1IndirectCustomersDetailResponseData
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Total = None
        self._SubAgentUin = None
        self._SubAgentName = None
        self._Data = None
        self._RequestId = None

    @property
    def Total(self):
        r"""The number of indirect sub-customers of a distributor.
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def SubAgentUin(self):
        r"""Second-level reseller UIN.
        :rtype: int
        """
        return self._SubAgentUin

    @SubAgentUin.setter
    def SubAgentUin(self, SubAgentUin):
        self._SubAgentUin = SubAgentUin

    @property
    def SubAgentName(self):
        r"""Second-Level reseller name.
        :rtype: str
        """
        return self._SubAgentName

    @SubAgentName.setter
    def SubAgentName(self, SubAgentName):
        self._SubAgentName = SubAgentName

    @property
    def Data(self):
        r"""Indirect sub-customer information.
        :rtype: list of QueryT1IndirectCustomersDetailResponseData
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
        self._Total = params.get("Total")
        self._SubAgentUin = params.get("SubAgentUin")
        self._SubAgentName = params.get("SubAgentName")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = QueryT1IndirectCustomersDetailResponseData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QueryT1IndirectCustomersDetailResponseData(AbstractModel):
    r"""Query data of indirect sub-customers of a first-level distributor.

    Callable roles: Distributor

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer uin.
        :type ClientUin: int
        :param _ClientName: Customer name.
        :type ClientName: str
        :param _ClientBindTime: The time when a sub-customer binds a second-level reseller, time zone: UTC+08:00.
        :type ClientBindTime: str
        """
        self._ClientUin = None
        self._ClientName = None
        self._ClientBindTime = None

    @property
    def ClientUin(self):
        r"""Customer uin.
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def ClientName(self):
        r"""Customer name.
        :rtype: str
        """
        return self._ClientName

    @ClientName.setter
    def ClientName(self, ClientName):
        self._ClientName = ClientName

    @property
    def ClientBindTime(self):
        r"""The time when a sub-customer binds a second-level reseller, time zone: UTC+08:00.
        :rtype: str
        """
        return self._ClientBindTime

    @ClientBindTime.setter
    def ClientBindTime(self, ClientBindTime):
        self._ClientBindTime = ClientBindTime


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._ClientName = params.get("ClientName")
        self._ClientBindTime = params.get("ClientBindTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherAmountByUinItem(AbstractModel):
    r"""Customer voucher quota

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        :param _TotalAmount: Voucher quota
        :type TotalAmount: float
        :param _RemainAmount: Voucher amount
        :type RemainAmount: float
        """
        self._ClientUin = None
        self._TotalAmount = None
        self._RemainAmount = None

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def TotalAmount(self):
        r"""Voucher quota
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def RemainAmount(self):
        r"""Voucher amount
        :rtype: float
        """
        return self._RemainAmount

    @RemainAmount.setter
    def RemainAmount(self, RemainAmount):
        self._RemainAmount = RemainAmount


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._TotalAmount = params.get("TotalAmount")
        self._RemainAmount = params.get("RemainAmount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherAmountByUinRequest(AbstractModel):
    r"""QueryVoucherAmountByUin request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUins: Customer UIN list. Array length value: 1-20.
        :type ClientUins: list of int non-negative
        """
        self._ClientUins = None

    @property
    def ClientUins(self):
        r"""Customer UIN list. Array length value: 1-20.
        :rtype: list of int non-negative
        """
        return self._ClientUins

    @ClientUins.setter
    def ClientUins(self, ClientUins):
        self._ClientUins = ClientUins


    def _deserialize(self, params):
        self._ClientUins = params.get("ClientUins")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherAmountByUinResponse(AbstractModel):
    r"""QueryVoucherAmountByUin response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Customer voucher quota information
        :type Data: list of QueryVoucherAmountByUinItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Customer voucher quota information
        :rtype: list of QueryVoucherAmountByUinItem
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
                obj = QueryVoucherAmountByUinItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QueryVoucherListByUinItem(AbstractModel):
    r"""Voucher information of a single customer

    """

    def __init__(self):
        r"""
        :param _ClientUin: Customer UIN
        :type ClientUin: int
        :param _TotalCount: The total number of vouchers
        :type TotalCount: int
        :param _Data: Voucher details
        :type Data: list of QueryVoucherListByUinVoucherItem
        """
        self._ClientUin = None
        self._TotalCount = None
        self._Data = None

    @property
    def ClientUin(self):
        r"""Customer UIN
        :rtype: int
        """
        return self._ClientUin

    @ClientUin.setter
    def ClientUin(self, ClientUin):
        self._ClientUin = ClientUin

    @property
    def TotalCount(self):
        r"""The total number of vouchers
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Data(self):
        r"""Voucher details
        :rtype: list of QueryVoucherListByUinVoucherItem
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data


    def _deserialize(self, params):
        self._ClientUin = params.get("ClientUin")
        self._TotalCount = params.get("TotalCount")
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = QueryVoucherListByUinVoucherItem()
                obj._deserialize(item)
                self._Data.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherListByUinRequest(AbstractModel):
    r"""QueryVoucherListByUin request structure.

    """

    def __init__(self):
        r"""
        :param _ClientUins: Customer UIN list. Array length value: 1-20.
        :type ClientUins: list of int non-negative
        :param _Status: Voucher status. If this parameter is not passed in, all status will be queried by default. Valid values: `Unused`, `Used`, `Expired`.
        :type Status: str
        """
        self._ClientUins = None
        self._Status = None

    @property
    def ClientUins(self):
        r"""Customer UIN list. Array length value: 1-20.
        :rtype: list of int non-negative
        """
        return self._ClientUins

    @ClientUins.setter
    def ClientUins(self, ClientUins):
        self._ClientUins = ClientUins

    @property
    def Status(self):
        r"""Voucher status. If this parameter is not passed in, all status will be queried by default. Valid values: `Unused`, `Used`, `Expired`.
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._ClientUins = params.get("ClientUins")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherListByUinResponse(AbstractModel):
    r"""QueryVoucherListByUin response structure.

    """

    def __init__(self):
        r"""
        :param _Data: Customer voucher information
        :type Data: list of QueryVoucherListByUinItem
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""Customer voucher information
        :rtype: list of QueryVoucherListByUinItem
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
                obj = QueryVoucherListByUinItem()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class QueryVoucherListByUinVoucherItem(AbstractModel):
    r"""Customer voucher information

    """

    def __init__(self):
        r"""
        :param _VoucherId: Voucher ID
        :type VoucherId: str
        :param _VoucherStatus: Voucher status
        :type VoucherStatus: str
        :param _TotalAmount: Voucher value
        :type TotalAmount: float
        :param _RemainAmount: Balance
        :type RemainAmount: float
        """
        self._VoucherId = None
        self._VoucherStatus = None
        self._TotalAmount = None
        self._RemainAmount = None

    @property
    def VoucherId(self):
        r"""Voucher ID
        :rtype: str
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def VoucherStatus(self):
        r"""Voucher status
        :rtype: str
        """
        return self._VoucherStatus

    @VoucherStatus.setter
    def VoucherStatus(self, VoucherStatus):
        self._VoucherStatus = VoucherStatus

    @property
    def TotalAmount(self):
        r"""Voucher value
        :rtype: float
        """
        return self._TotalAmount

    @TotalAmount.setter
    def TotalAmount(self, TotalAmount):
        self._TotalAmount = TotalAmount

    @property
    def RemainAmount(self):
        r"""Balance
        :rtype: float
        """
        return self._RemainAmount

    @RemainAmount.setter
    def RemainAmount(self, RemainAmount):
        self._RemainAmount = RemainAmount


    def _deserialize(self, params):
        self._VoucherId = params.get("VoucherId")
        self._VoucherStatus = params.get("VoucherStatus")
        self._TotalAmount = params.get("TotalAmount")
        self._RemainAmount = params.get("RemainAmount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryVoucherPoolRequest(AbstractModel):
    r"""QueryVoucherPool request structure.

    """


class QueryVoucherPoolResponse(AbstractModel):
    r"""QueryVoucherPool response structure.

    """

    def __init__(self):
        r"""
        :param _AgentName: Reseller name
        :type AgentName: str
        :param _AccountType: Reseller role type (1: Reseller; 2: Distributor; 3: Second-level reseller)
        :type AccountType: int
        :param _TotalQuota: Total quota
        :type TotalQuota: float
        :param _RemainingQuota: Remaining quota
        :type RemainingQuota: float
        :param _IssuedNum: The number of issued vouchers
        :type IssuedNum: int
        :param _RequestId: The unique request ID, generated by the server, will be returned for every request (if the request fails to reach the server for other reasons, the request will not obtain a RequestId). RequestId is required for locating a problem.
        :type RequestId: str
        """
        self._AgentName = None
        self._AccountType = None
        self._TotalQuota = None
        self._RemainingQuota = None
        self._IssuedNum = None
        self._RequestId = None

    @property
    def AgentName(self):
        r"""Reseller name
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def AccountType(self):
        r"""Reseller role type (1: Reseller; 2: Distributor; 3: Second-level reseller)
        :rtype: int
        """
        return self._AccountType

    @AccountType.setter
    def AccountType(self, AccountType):
        self._AccountType = AccountType

    @property
    def TotalQuota(self):
        r"""Total quota
        :rtype: float
        """
        return self._TotalQuota

    @TotalQuota.setter
    def TotalQuota(self, TotalQuota):
        self._TotalQuota = TotalQuota

    @property
    def RemainingQuota(self):
        r"""Remaining quota
        :rtype: float
        """
        return self._RemainingQuota

    @RemainingQuota.setter
    def RemainingQuota(self, RemainingQuota):
        self._RemainingQuota = RemainingQuota

    @property
    def IssuedNum(self):
        r"""The number of issued vouchers
        :rtype: int
        """
        return self._IssuedNum

    @IssuedNum.setter
    def IssuedNum(self, IssuedNum):
        self._IssuedNum = IssuedNum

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
        self._AgentName = params.get("AgentName")
        self._AccountType = params.get("AccountType")
        self._TotalQuota = params.get("TotalQuota")
        self._RemainingQuota = params.get("RemainingQuota")
        self._IssuedNum = params.get("IssuedNum")
        self._RequestId = params.get("RequestId")


class RegionSummaryOverviewItem(AbstractModel):
    r"""Region details in the customer bill data totaled by region

    """

    def __init__(self):
        r"""
        :param _RegionId: Region id.
        :type RegionId: str
        :param _RegionName: Region name.
        :type RegionName: str
        :param _OriginalCost: Actual total consumption, up to 8 decimal places.
        :type OriginalCost: str
        :param _VoucherPayAmount: Voucher payment amount, up to 8 decimal places.
        :type VoucherPayAmount: str
        :param _TotalCost: Total consumption, up to 8 decimal places.
        :type TotalCost: str
        """
        self._RegionId = None
        self._RegionName = None
        self._OriginalCost = None
        self._VoucherPayAmount = None
        self._TotalCost = None

    @property
    def RegionId(self):
        r"""Region id.
        :rtype: str
        """
        return self._RegionId

    @RegionId.setter
    def RegionId(self, RegionId):
        self._RegionId = RegionId

    @property
    def RegionName(self):
        r"""Region name.
        :rtype: str
        """
        return self._RegionName

    @RegionName.setter
    def RegionName(self, RegionName):
        self._RegionName = RegionName

    @property
    def OriginalCost(self):
        r"""Actual total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def VoucherPayAmount(self):
        r"""Voucher payment amount, up to 8 decimal places.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def TotalCost(self):
        r"""Total consumption, up to 8 decimal places.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost


    def _deserialize(self, params):
        self._RegionId = params.get("RegionId")
        self._RegionName = params.get("RegionName")
        self._OriginalCost = params.get("OriginalCost")
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._TotalCost = params.get("TotalCost")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SendVerifyCodeRequest(AbstractModel):
    r"""SendVerifyCode request structure.

    """

    def __init__(self):
        r"""
        :param _CountryCode: Country code.
Parameter value is not allowed to be 7,380,86.
        :type CountryCode: str
        :param _PhoneNum: Mobile number.
The caller needs to ensure the validity and correctness of the mobile number. A global mobile number within a range of 1-32 digits is allowed.No need to add CountryCode before mobile number.
        :type PhoneNum: str
        """
        self._CountryCode = None
        self._PhoneNum = None

    @property
    def CountryCode(self):
        r"""Country code.
Parameter value is not allowed to be 7,380,86.
        :rtype: str
        """
        return self._CountryCode

    @CountryCode.setter
    def CountryCode(self, CountryCode):
        self._CountryCode = CountryCode

    @property
    def PhoneNum(self):
        r"""Mobile number.
The caller needs to ensure the validity and correctness of the mobile number. A global mobile number within a range of 1-32 digits is allowed.No need to add CountryCode before mobile number.
        :rtype: str
        """
        return self._PhoneNum

    @PhoneNum.setter
    def PhoneNum(self, PhoneNum):
        self._PhoneNum = PhoneNum


    def _deserialize(self, params):
        self._CountryCode = params.get("CountryCode")
        self._PhoneNum = params.get("PhoneNum")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SendVerifyCodeResponse(AbstractModel):
    r"""SendVerifyCode response structure.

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


class SummaryDetails(AbstractModel):
    r"""Detailed summary by billing dimension

    """

    def __init__(self):
        r"""
        :param _Business: Product information list.
        :type Business: list of BusinessInfo
        :param _OriginalCost: Original price.
        :type OriginalCost: str
        :param _VoucherPayAmount: Voucher amount.
        :type VoucherPayAmount: str
        :param _RICost: RI deduction.
        :type RICost: str
        :param _TotalCost: <TOTAL_AMOUNT>.
        :type TotalCost: str
        :param _GroupKey: Classification dimension summary key.
        :type GroupKey: str
        :param _GroupValue: Summary value by classification dimension.
        :type GroupValue: str
        """
        self._Business = None
        self._OriginalCost = None
        self._VoucherPayAmount = None
        self._RICost = None
        self._TotalCost = None
        self._GroupKey = None
        self._GroupValue = None

    @property
    def Business(self):
        r"""Product information list.
        :rtype: list of BusinessInfo
        """
        return self._Business

    @Business.setter
    def Business(self, Business):
        self._Business = Business

    @property
    def OriginalCost(self):
        r"""Original price.
        :rtype: str
        """
        return self._OriginalCost

    @OriginalCost.setter
    def OriginalCost(self, OriginalCost):
        self._OriginalCost = OriginalCost

    @property
    def VoucherPayAmount(self):
        r"""Voucher amount.
        :rtype: str
        """
        return self._VoucherPayAmount

    @VoucherPayAmount.setter
    def VoucherPayAmount(self, VoucherPayAmount):
        self._VoucherPayAmount = VoucherPayAmount

    @property
    def RICost(self):
        r"""RI deduction.
        :rtype: str
        """
        return self._RICost

    @RICost.setter
    def RICost(self, RICost):
        self._RICost = RICost

    @property
    def TotalCost(self):
        r"""<TOTAL_AMOUNT>.
        :rtype: str
        """
        return self._TotalCost

    @TotalCost.setter
    def TotalCost(self, TotalCost):
        self._TotalCost = TotalCost

    @property
    def GroupKey(self):
        r"""Classification dimension summary key.
        :rtype: str
        """
        return self._GroupKey

    @GroupKey.setter
    def GroupKey(self, GroupKey):
        self._GroupKey = GroupKey

    @property
    def GroupValue(self):
        r"""Summary value by classification dimension.
        :rtype: str
        """
        return self._GroupValue

    @GroupValue.setter
    def GroupValue(self, GroupValue):
        self._GroupValue = GroupValue


    def _deserialize(self, params):
        if params.get("Business") is not None:
            self._Business = []
            for item in params.get("Business"):
                obj = BusinessInfo()
                obj._deserialize(item)
                self._Business.append(obj)
        self._OriginalCost = params.get("OriginalCost")
        self._VoucherPayAmount = params.get("VoucherPayAmount")
        self._RICost = params.get("RICost")
        self._TotalCost = params.get("TotalCost")
        self._GroupKey = params.get("GroupKey")
        self._GroupValue = params.get("GroupValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TagInfo(AbstractModel):
    r"""Cost Allocation Tags

    """

    def __init__(self):
        r"""
        :param _TagKey: Tag key.
        :type TagKey: str
        :param _TagValue: Tag value.
        :type TagValue: str
        """
        self._TagKey = None
        self._TagValue = None

    @property
    def TagKey(self):
        r"""Tag key.
        :rtype: str
        """
        return self._TagKey

    @TagKey.setter
    def TagKey(self, TagKey):
        self._TagKey = TagKey

    @property
    def TagValue(self):
        r"""Tag value.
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
        


class TradeOneNode(AbstractModel):
    r"""Primary Industry Information

    """

    def __init__(self):
        r"""
        :param _Id: Layer-1 industry id.
        :type Id: str
        :param _Name: Layer-1 industry name.
        :type Name: str
        :param _Children: Layer-2 industries corresponding to the layer-1 industry.
        :type Children: list of TradeTwoNode
        """
        self._Id = None
        self._Name = None
        self._Children = None

    @property
    def Id(self):
        r"""Layer-1 industry id.
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""Layer-1 industry name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Children(self):
        r"""Layer-2 industries corresponding to the layer-1 industry.
        :rtype: list of TradeTwoNode
        """
        return self._Children

    @Children.setter
    def Children(self, Children):
        self._Children = Children


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        if params.get("Children") is not None:
            self._Children = []
            for item in params.get("Children"):
                obj = TradeTwoNode()
                obj._deserialize(item)
                self._Children.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TradeTwoNode(AbstractModel):
    r"""Secondary Industry Information

    """

    def __init__(self):
        r"""
        :param _Id: Secondary industry id.
        :type Id: str
        :param _Name: Secondary industry name.
        :type Name: str
        :param _TradeInfo: Industry information.
        :type TradeInfo: str
        """
        self._Id = None
        self._Name = None
        self._TradeInfo = None

    @property
    def Id(self):
        r"""Secondary industry id.
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Name(self):
        r"""Secondary industry name.
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TradeInfo(self):
        r"""Industry information.
        :rtype: str
        """
        return self._TradeInfo

    @TradeInfo.setter
    def TradeInfo(self, TradeInfo):
        self._TradeInfo = TradeInfo


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Name = params.get("Name")
        self._TradeInfo = params.get("TradeInfo")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UsageDetail(AbstractModel):
    r"""Voucher usage details

    """

    def __init__(self):
        r"""
        :param _Id: Voucher log ID
        :type Id: int
        :param _VoucherId: Voucher ID.
        :type VoucherId: str
        :param _DealName: Order ID
        :type DealName: str
        :param _BillId: Billing ID
        :type BillId: str
        :param _Amount: Amount
        :type Amount: float
        :param _PayMode: Payment mode
        :type PayMode: str
        :param _ProductCode: Order product code
        :type ProductCode: str
        :param _SubProductCode: Sub-product code
        :type SubProductCode: str
        :param _ProductCodeName: Product name of the order
        :type ProductCodeName: str
        :param _SubProductCodeName: Subproduct name of the order
        :type SubProductCodeName: str
        :param _PayTime: Order payment time
        :type PayTime: str
        :param _CompletionTime: Order completion time
        :type CompletionTime: str
        :param _OwnerUin: Order owner uin
        :type OwnerUin: int
        """
        self._Id = None
        self._VoucherId = None
        self._DealName = None
        self._BillId = None
        self._Amount = None
        self._PayMode = None
        self._ProductCode = None
        self._SubProductCode = None
        self._ProductCodeName = None
        self._SubProductCodeName = None
        self._PayTime = None
        self._CompletionTime = None
        self._OwnerUin = None

    @property
    def Id(self):
        r"""Voucher log ID
        :rtype: int
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def VoucherId(self):
        r"""Voucher ID.
        :rtype: str
        """
        return self._VoucherId

    @VoucherId.setter
    def VoucherId(self, VoucherId):
        self._VoucherId = VoucherId

    @property
    def DealName(self):
        r"""Order ID
        :rtype: str
        """
        return self._DealName

    @DealName.setter
    def DealName(self, DealName):
        self._DealName = DealName

    @property
    def BillId(self):
        r"""Billing ID
        :rtype: str
        """
        return self._BillId

    @BillId.setter
    def BillId(self, BillId):
        self._BillId = BillId

    @property
    def Amount(self):
        r"""Amount
        :rtype: float
        """
        return self._Amount

    @Amount.setter
    def Amount(self, Amount):
        self._Amount = Amount

    @property
    def PayMode(self):
        r"""Payment mode
        :rtype: str
        """
        return self._PayMode

    @PayMode.setter
    def PayMode(self, PayMode):
        self._PayMode = PayMode

    @property
    def ProductCode(self):
        r"""Order product code
        :rtype: str
        """
        return self._ProductCode

    @ProductCode.setter
    def ProductCode(self, ProductCode):
        self._ProductCode = ProductCode

    @property
    def SubProductCode(self):
        r"""Sub-product code
        :rtype: str
        """
        return self._SubProductCode

    @SubProductCode.setter
    def SubProductCode(self, SubProductCode):
        self._SubProductCode = SubProductCode

    @property
    def ProductCodeName(self):
        r"""Product name of the order
        :rtype: str
        """
        return self._ProductCodeName

    @ProductCodeName.setter
    def ProductCodeName(self, ProductCodeName):
        self._ProductCodeName = ProductCodeName

    @property
    def SubProductCodeName(self):
        r"""Subproduct name of the order
        :rtype: str
        """
        return self._SubProductCodeName

    @SubProductCodeName.setter
    def SubProductCodeName(self, SubProductCodeName):
        self._SubProductCodeName = SubProductCodeName

    @property
    def PayTime(self):
        r"""Order payment time
        :rtype: str
        """
        return self._PayTime

    @PayTime.setter
    def PayTime(self, PayTime):
        self._PayTime = PayTime

    @property
    def CompletionTime(self):
        r"""Order completion time
        :rtype: str
        """
        return self._CompletionTime

    @CompletionTime.setter
    def CompletionTime(self, CompletionTime):
        self._CompletionTime = CompletionTime

    @property
    def OwnerUin(self):
        r"""Order owner uin
        :rtype: int
        """
        return self._OwnerUin

    @OwnerUin.setter
    def OwnerUin(self, OwnerUin):
        self._OwnerUin = OwnerUin


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._VoucherId = params.get("VoucherId")
        self._DealName = params.get("DealName")
        self._BillId = params.get("BillId")
        self._Amount = params.get("Amount")
        self._PayMode = params.get("PayMode")
        self._ProductCode = params.get("ProductCode")
        self._SubProductCode = params.get("SubProductCode")
        self._ProductCodeName = params.get("ProductCodeName")
        self._SubProductCodeName = params.get("SubProductCodeName")
        self._PayTime = params.get("PayTime")
        self._CompletionTime = params.get("CompletionTime")
        self._OwnerUin = params.get("OwnerUin")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        