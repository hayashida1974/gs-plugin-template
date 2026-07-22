<%@ page pageEncoding="UTF-8" contentType="text/html; charset=UTF-8"%>
<%@ taglib uri="http://struts.apache.org/tags-html" prefix="html" %>
<%@ taglib uri="http://struts.apache.org/tags-bean" prefix="bean" %>
<%@ taglib uri="http://struts.apache.org/tags-logic" prefix="logic" %>
<%@ taglib uri="http://struts.apache.org/tags-nested" prefix="nested" %>
<%@ taglib uri="/WEB-INF/ctag-css.tld" prefix="theme" %>
<%@ taglib uri="/WEB-INF/ctag-message.tld" prefix="gsmsg" %>

<%@ page import="jp.groupsession.v2.cmn.GSConst" %>
<!DOCTYPE html>

<html:html>
<head>
<LINK REL="SHORTCUT ICON" href="../common/images/favicon.ico">
<title>GROUPSESSION MyPlugin</title>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
<script src="../common/js/jquery-3.3.1.min.js?<%= GSConst.VERSION_PARAM %>"></script>
<script src="../common/js/cmd.js?<%= GSConst.VERSION_PARAM %>"></script>
<link rel=stylesheet href='../common/css/bootstrap-reboot.css?<%= GSConst.VERSION_PARAM %>' type='text/css'>
<link rel=stylesheet href='../common/css/layout.css?<%= GSConst.VERSION_PARAM %>' type='text/css'>
<link rel=stylesheet href='../common/css/all.css?<%= GSConst.VERSION_PARAM %>' type='text/css'>
<theme:css filename="theme.css"/>
</head>

<body>
<html:form action="/plugin-id/main_list">
<input type="hidden" name="CMD" value="">

<%@ include file="/WEB-INF/plugin/common/jsp/header001.jsp" %>

<!-- 検索条件 -->
<table width="100%" class="myplugin_search">
<tr>
	<td>
		キーワード（名称の部分一致）：
		<html:text property="keyword" size="30" />
		<html:submit value="検索" />
	</td>
</tr>
</table>

<!-- 一覧 -->
<table width="100%" class="myplugin_list" cellspacing="0" cellpadding="0">
<tr class="myplugin_list_header">
	<th>ID</th>
	<th>名称</th>
	<th>登録日</th>
</tr>
<logic:iterate id="row" name="tplMainListForm" property="resultList">
<tr>
	<td><bean:write name="row" property="id" /></td>
	<td><bean:write name="row" property="name" /></td>
	<td><bean:write name="row" property="regDate" /></td>
</tr>
</logic:iterate>
<logic:empty name="tplMainListForm" property="resultList">
<tr>
	<td colspan="3" class="myplugin_list_empty">該当するデータがありません。</td>
</tr>
</logic:empty>
</table>

<%@ include file="/WEB-INF/plugin/common/jsp/footer001.jsp" %>
</html:form>
</body>
</html:html>

