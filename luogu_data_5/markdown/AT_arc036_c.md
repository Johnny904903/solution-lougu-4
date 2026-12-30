# AT_arc036_c [ARC036C] 偶然ジェネレータ

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc036_c

## 题目描述

### 题目简介
有一个长度为$N$的数列，其仅由$0,1$构成。

现在，有一些地方需要填充，这些地方用问号来代替。

需要知道，有几种方案来填充问号，使得无论从数列中取出怎样的**连续的**子数列，其子数列中所包含的$0$的个数和$1$的个数的差都必须在$K$以下。

## 输入格式

- 在第$1$行中，有两个正整数$N(1 \le N \le 300)$和$K(1 \le K \le N)$。这表示数列的长度为$N$，子数列允许的最大差为$K$。
- 第$2$行提供长度为$N$的字符串，表示这个数列。字符串仅由$0$、$1$和问号构成
  - 如果从左起$i$个字符是$0$，则表示随机数表的第$i$个元素必须是$0$。
  - 如果从左起$i$个字符是$1$，则表示随机数表的第$i$个元素必须是$1$。
  - 如果从左起第$i$个字符是问号，则随机数表的第$i$个元素是$0$和$1$都可以（也就是需要填充）。

## 输出格式

输出填充数列中问号的方案的总数对$10^9+7$取模，**末尾要换行。**

## 样例

### 样例输入 #1

```text
9 4
?011?1110
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
9 3
?011?1110
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
9 1
???1?????
```

### 样例输出 #3

```text
1
```

### 样例输入 #4

```text
12 5
???0??1??11?
```

### 样例输出 #4

```text
172
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：ARC036C-solution

- 作者：igAC（UID 780168）
- 发布时间：2023-07-16 16:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s4vu95bk

# $\text{Describe}$

[洛谷 link](https://www.luogu.com.cn/problem/AT_arc036_c)

[ATlink](https://atcoder.jp/contests/arc036/tasks/arc036_c)

[更好的阅读体验](https://www.luogu.com.cn/blog/780168/solution-at-arc036-c)

简要题意：

给定一个只包含 ``1`` ``0`` ``?`` 的字符串，你要用 ``0`` 和 ``1`` 来替换 ``?``。

询问使所有子序列（连续）的 ``0`` ``1`` 字符数量差不超过 $K$ 的填法数量。

# $\text{Solution}$

很考验思维的一道妙妙题。

设 $f_{i,j,k}$ 表示当前枚举到第 $i$ 位，以这一位为终点的子序列 ``1`` 最多比 ``0`` 多 $j$ 个，以这一位为终点的子序列 ``0`` 最多比 ``1`` 多 $k$ 个的填法数量。

这样我们就保证了每一个状态都使合法的。

如下例：

``010101100111100``

对于最后一位来说：

``1`` 最多比 ``0`` 多 $2$ 个：``010101100|111100``。

``0`` 最多比 ``1`` 多 $2$ 个：``0101011001111|00``。

转移十分显然：

如果这一位是 ``1``：那么以这一位为终点的子序列 ``1`` 比 ``0`` 多的个数会大一，而 ``0`` 相反。

即 ```f[i+1][j+1][max(0,k-1)]+=f[i][j][k]```。

如果这一位是 ``0``：同理 ```f[i+1][max(0,j-1)][k+1]+=f[i][j][k]```。

如果这一位是 ``?`` 就包含了以上两种情况，不再多赘述。

这道题的难点就是 $\text{DP}$ 状态的设计比较困难，需要较强的思维能力。

具体实现可以参考代码，代码会给出记忆化搜索和普通 $\text{DP}$ 的实现。

# $\text{Code}$

**注意：输出一定要换行，不换行会 WA。**

$\text{Code1}$：记忆化搜索。

```cpp
#include<bits/stdc++.h>
#define N 305
#define Mod 1000000007
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
int n,k;
int f[N][N][N];
string s;
int dfs(int now,int a,int b){
	if(a>k || b>k) return 0;
	if(~f[now][a][b]) return f[now][a][b]%Mod;
	if(now==n) return 1;
	f[now][a][b]=0;
	if(s[now]=='1') f[now][a][b]+=dfs(now+1,a+1,max(0,b-1))%Mod;
	if(s[now]=='0') f[now][a][b]+=dfs(now+1,max(a-1,0),b+1)%Mod;
	if(s[now]=='?'){
		f[now][a][b]+=dfs(now+1,a+1,max(0,b-1))%Mod;
		f[now][a][b]+=dfs(now+1,max(a-1,0),b+1)%Mod;
	}
	return f[now][a][b]%Mod;
}
int main(){
	n=read(),k=read();
	cin>>s;
	memset(f,-1,sizeof(f));
	printf("%d\n",dfs(0,0,0))%Mod;
	return 0;
}
```

$\text{Code2}$：普通 $\text{DP}$。

```cpp
#include<bits/stdc++.h>
#define N 305
#define Mod 1000000007
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
int n,K,f[N][N][N],ans;
string s;
int main(){
	n=read(),K=read();
	cin>>s;f[0][0][0]=1;
	for(int i=0;i<n;++i){
		for(int j=0;j<=K;++j){
			for(int k=0;k<=K;++k){
				if(s[i]=='0') f[i+1][max(0,j-1)][k+1]=(f[i+1][max(0,j-1)][k+1]+f[i][j][k])%Mod;
				if(s[i]=='1') f[i+1][j+1][max(0,k-1)]=(f[i+1][j+1][max(0,k-1)]+f[i][j][k])%Mod;
				if(s[i]=='?'){
					f[i+1][max(0,j-1)][k+1]=(f[i+1][max(0,j-1)][k+1]+f[i][j][k])%Mod;
					f[i+1][j+1][max(0,k-1)]=(f[i+1][j+1][max(0,k-1)]+f[i][j][k])%Mod;
				}
			}
		}
	}
	for(int i=0;i<=K;++i){
		for(int j=0;j<=K;++j){
			ans=(ans+f[n][i][j])%Mod;
		}
	}
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 2：ARC036C-Special Solution（虽然并不是特别 Special）

- 作者：zls_XICK（UID 1074558）
- 发布时间：2026-07-21 15:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2nsbm8lw

## Link

[AtCoder Link](https://atcoder.jp/contests/arc036/tasks/arc036_c)

[Luogu Link](https://www.luogu.com.cn/problem/AT_arc036_c)

## 概述

题意很清晰，`0`、`1` 个数差不超过 $K$ 的序列数。

命 $dp_{i,j,l}$ 表示位置 $i$，`1` 最多比 `0` 多 $j$ 个、`0` 最多比 `1` 多 $l$ 个的解法已经由 [@igAC]()、[@qnqfff]() 大佬提供了，这里蒟蒻提出一种比较不一样的。

## 正文

考虑把 `0` 视为 $-1$，`1` 视为 $+1$，类似于括号匹配的理解。

于是这个序列便变成了一条折线（画功不好，求放过 awa）：

![](https://cdn.luogu.com.cn/upload/image_hosting/shw0evnw.png)

`0`、`1` 的个数差异就变成了折线的最值之差。

从这里我们可以很容易想到一种 $O(n^4)$ 的方法，对当前位置、$+1$ 数、$-1$ 数、最值差分别枚举进行 DP。

但我们真的要维护这么多吗？

还是刚刚的图，对于新的点，我们考虑改变的是它与**序列最大值、最小值**的距离，而这二者的和就是折线的最值差。

于是我们定义 $dp_{i,j,l}$ 表示位置 $i$，距折线最大值为 $j$，距折线最小值为 $l$ 的方案数。



初始化 $dp_{0,0,0}$ 为 $1$。

转移和统计答案是简单的。

若 $j+l>K$ 就跳出，这是显然的。

以当前字符为 `0` 为例，相当于折线 $-1$，新的 $l$ 变为 $l-1$ 或 $0$（当前是新的折线最小值就为 $0$），$j$ 变为 $j+1$（因为离最大值距离变远）。

$$dp_{i,j+1,l'}=dp_{i,j+1,l'}+dp_{i-1,j,l}$$

对 `1` 同理，`?` 即上面两种情况同时进行。

要注意一下新的 $j+1+l'$ 也可能大于 $K$，要及时排除。

答案就是 $\sum_{j+l \le K}{dp_{n,j,l}}$，直接累计即可。

## 杂项

本题在 AtCoder 评测时，答案末尾的换行是必要的，~~蒟蒻因此 WA 了一发~~。

注意取模和 ``long long`` 即可。

## AC code

```cpp
#include <bits/stdc++.h>
#define ll long long
#define zls rp++
using namespace std;
const ll md=1e9+7;
ll n,k;
string s;
ll dp[305][305][305];//dp[i][j][l]:pos=i,j->max,l->min
void work(){
	cin>>n>>k;
	cin>>s;s=" "+s;
	dp[0][0][0]=1;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=k;j++){
			for(int l=0;l<=k;l++){
				if(j+l>k)break;
				if(s[i]=='0'){
					int dn=max(0,l-1);
					if(j+1+dn>k)continue;
					dp[i][j+1][dn]=(dp[i][j+1][dn]+dp[i-1][j][l])%md;
				}
				if(s[i]=='1'){
					int up=max(0,j-1);
					if(l+1+up>k)continue;
					dp[i][up][l+1]=(dp[i][up][l+1]+dp[i-1][j][l])%md;
				}
				if(s[i]=='?'){
					int dn=max(0,l-1),up=max(0,j-1);
					if(j+1+dn<=k)dp[i][j+1][dn]=(dp[i][j+1][dn]+dp[i-1][j][l])%md;
					if(l+1+up<=k)dp[i][up][l+1]=(dp[i][up][l+1]+dp[i-1][j][l])%md;
				}
			}
		}
	}
	ll ans=0;
	for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)
		if(i+j<=k)ans=(ans+dp[n][i][j])%md;
	cout<<ans<<"\n";
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	work();
	return 0;
}
```

---

### 题解 3：题解：AT_arc036_c [ARC036C] 偶然ジェネレータ

- 作者：qnqfff（UID 304534）
- 发布时间：2024-10-12 08:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j7ol1o5u

### 思路

考虑设 $dp_{u,x,y}$ 表示考虑到前 $u$ 位，以当前为结尾的子序列 $0$ 最多比 $1$ 多 $x$ 个，$1$ 最多比 $0$ 多 $y$ 个，每次如果当前这位是 $0$ 就让 $x$ 加一，$y$ 减一，是 $1$ 则相反，直接记搜即可，没什么细节。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
const int mod=1e9+7;
using namespace std;
int read(){int p=0,flg=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') flg=-1;c=getchar();}while(c>='0'&&c<='9'){p=p*10+c-'0';c=getchar();}return p*flg;}
int n,k,dp[310][310][310];string s;
signed main(){
	n=read();k=read();cin>>s;s=" "+s;
	function<int(int,int,int)>dfs=[&](int u,int x,int y){
		if(x>k||y>k) return 0ll;if(u>n) return 1ll;if(~dp[u][x][y]) return dp[u][x][y];
		int res=0;if(s[u]^'1') (res+=dfs(u+1,x+1,max(0ll,y-1)))%=mod;if(s[u]^'0') (res+=dfs(u+1,max(0ll,x-1),y+1))%=mod;return dp[u][x][y]=res;
	};
	memset(dp,-1,sizeof(dp));cout<<dfs(1,0,0)<<'\n';
	return 0;
}
```

---

