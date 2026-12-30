# AT_arc104_c [ARC104C] Fair Elevator

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc104_c

## 题目描述

有一栋由 $2N$ 层组成的大楼，每层从下到上依次编号为 $1, 2, \ldots, 2N$。

这栋大楼的电梯只运行了一次，从 $1$ 楼到 $2N$ 楼。

在这次运行过程中，有 $N$ 个人进行了上下电梯的操作。第 $i$ 个人（$1 \leq i \leq N$）在 $A_i$ 楼上电梯，在 $B_i$ 楼下电梯。满足 $1 \leq A_i < B_i \leq 2N$，且每一层只有一人上下电梯。

此外，这 $N$ 个人都很挑剔，因此满足以下条件：

- 对于第 $i$ 个人（$1 \leq i \leq N$），当他在电梯内时，其他人上下电梯的次数记为 $C_i (= B_i - A_i - 1)$，则有：
  - 如果存在某一时刻第 $i$ 个人和第 $j$ 个人同时在电梯内，则 $C_i = C_j$。

$A, B$ 的记录被保存了下来，但遗憾的是，部分记录丢失了。若 $A_i, B_i$ 丢失，则以 $-1$ 给出。

另外，剩下的记录也有可能是错误的。

请判断是否存在一种 $A, B$ 的组合，使得与现有记录不矛盾。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $B_1$ $A_2$ $B_2$ $\ldots$ $A_N$ $B_N$

## 输出格式

如果存在与现有记录不矛盾的 $A, B$ 的组合，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
1 -1
-1 4
-1 6
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
2
1 4
2 3
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
2
4 1
2 4
```

### 样例输出 #3

```text
No
```

## 提示

### 限制条件

- $1 \leq N \leq 100$
- $A_i = -1$ 或 $1 \leq A_i \leq 2N$
- $B_i = -1$ 或 $1 \leq B_i \leq 2N$
- 所有输入均为整数

### 样例解释 1

例如，若 $B_1 = 3, A_2 = 2, A_3 = 5$，则可以满足所有条件。在这种情况下，第 $1$ 个人和第 $2$ 个人有一段时间同时在电梯内，但 $C_1 = C_2 = 1$，因此没有问题。

### 样例解释 2

第 $1$ 个人和第 $2$ 个人有一段时间同时在电梯内，但 $C_1 = 2, C_2 = 0$，因此至少有一条信息是错误的。

### 样例解释 3

看似所有记录都保留了，但显然存在矛盾。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：【ARC104C】题解

- 作者：james1BadCreeper（UID 187051）
- 发布时间：2022-11-21 17:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/5qyekx7s

先考虑几个基本条件：必须有 $b>a$，每一个位置最多有一个人上下，否则显然不合法。

发现 $n\le 100$，因此可以想的暴力一点。想要给 $-1$ 的位置填数字不太好搞，那么就依次考虑楼层，给楼层安排上这一层上或者是下的人。

设 $f(i)$ 代表考虑前 $i$ 层楼是否可以做到合法，初始时 $f(0)=1$，目标为 $f(2n)$。转移显然是：

$$
f(i)=\vee\{f(j-1)\wedge \text{calc}(j,i)\}(1\le j<i,2\mid i-j+1)
$$

注意区间长度一定要是 $2$ 的倍数，否则是不可能合法的（根本填不进去）。

现在问题就是如何实现判断区间合法的 `calc` 函数。显然这段区间必须是"封闭"的当中的任何位置都不可以跑到区间外面去。再就是必须在前半段上电梯，后半段下电梯，否则必定可以划分成更小的区间。此时上下电梯的位置必须是前半段中的第 $i$ 个和后半段中的第 $i$ 个，这样才能保证坐电梯的层数是相等的。

时间复杂度 $O(n^3)$。

```cpp
#include <iostream>
#include <cstdio>

using namespace std;

int n;
int a[105], b[105];
int cnt[205], p[205];
bool f[205];

bool calc(int L, int R)
{
    for (int i = L; i <= R; ++i) {
        // 在此处下，上来的地方小于 L
        if (p[i] < 0 && a[-p[i]] != -1 && a[-p[i]] < L) return false;
        // 在此处上，下去的地方大于 R
        if (p[i] > 0 && b[p[i]] != -1 && b[p[i]] > R) return false;
    }
    int half = (R - L + 1) >> 1;
    for (int i = L; i <= L + half - 1; ++i) {
        if (p[i] < 0) return false; // 前半段下，不行
        if (p[i + half] > 0) return false; // 后半段上，不行
        if (p[i] && p[i + half] && p[i] + p[i + half]) return false; // 距离不相等，不行
    }
    return true;
}

int main(void)
{
    scanf("%d", &n);
    for (int i = 1; i <= n; ++i) {
        scanf("%d%d", a + i, b + i);
        if (a[i] != -1 && b[i] != -1 && a[i] >= b[i]) return puts("No"), 0;
        if (a[i] != -1) ++cnt[a[i]], p[a[i]] = i;
        if (b[i] != -1) ++cnt[b[i]], p[b[i]] = -i;
    }
    n <<= 1;
    for (int i = 1; i <= n; ++i)
        if (cnt[i] > 1) return puts("No"), 0;
    f[0] = 1;
    for (int i = 1; i <= n; ++i)
        for (int j = ((i & 1) ? 2 : 1); j <= i; j += 2)
            if (f[j - 1]) f[i] |= calc(j, i);
    puts(f[n] ? "Yes" : "No");
    return 0;
}
```

---

### 题解 2：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：Solwek（UID 684960）
- 发布时间：2024-09-13 21:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ssv07ybs

这里提供一个 $O(n^2)$ 的做法。

首先，分析题目易得最后的电梯一定是可以分为若干段，且每段都是 $(x,y),(x+1,y+1),\dots,(x+k,y+k)$ 这个样子的。我们把 $x\sim (x+k)$ 叫做第一分段，把 $y\sim (y+k)$ 叫做第二分段。

那么我们可以考虑一个状态：$f_{i,j,0/1}$ 表示前 $i$ 层电梯，目前段的长度 $k=j$，且当前属于第一分段或第二分段时是否可行。

然后考虑转移，分两种情况：

第一种：当前层已经有人占领了，那么可以直接枚举段的长度，看是否能接上，然后分开转移即可。

第二种：当前层还没有人占领。考虑这个楼层作为左端点的情况，那么 $f_{i,j,0}$ 可以分两种情况转移。第一种是 $a_k=-1$ 且 $b_k=-1$，这种情况需要满足 $i+j-1$ 不能已经被人占领了。第二种是 $a_k=-1$ 且 $b_k\ne -1$，这种情况需要满足 $b_k=i+j-1$。如果这两种情况满足任意一种，那么 $f_{i,j,0}$ 可以从 $f_{i-1,j,0}$ 或 $Or^{2n}_{k=1}\ f_{i-1,k,1}$（$Or$ 表示或），然后对于右端点同理。

答案即为 $Or^{2n}_{i=1}\ f_{2n,i,1}$。

然后来计算一下复杂度，首先第一种情况是 $O(n^2)$，然后第二种情况你可以发现每个 $j$ 对应的合法左端点和右端点最多只有一个，所以只需要预处理出来即可，复杂度也为 $O(n^2)$。

综上所述，复杂度为 $O(n^2)$。

## code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

int mp[210],a[110],b[110],f[210][210][2],n;
int mp2[210],mp3[210];
void rp(int i){
	if(mp[i]<=2*n){
		int j=mp[i];
		int d=0;
		for(int k=0;k<=2*n;k++)if(f[i-1][k][1])d=1;
		for(int k=0;k<=2*n;k++){
			if(b[j]==-1&&mp[i+k+1]==0&&a[j]+k+1<=2*n){
				f[i][k][0]|=f[i-1][k][0];
				f[i][k][0]|=d;
			}else if(b[j]!=-1&&b[j]-a[j]-1==k){
				f[i][k][0]|=f[i-1][k][0];
				f[i][k][0]|=d;
			}
		}
	}else{
		int j=mp[i]-2*n;
		for(int k=0;k<i-1;k++){
			if(a[j]==-1&&mp[i-k-1]==0){
				f[i][k][1]|=f[i-1][k][0];
				f[i][k][1]|=f[i-1][k][1];
			}else if(a[j]!=-1&&b[j]-a[j]-1==k){
				f[i][k][1]|=f[i-1][k][0];
				f[i][k][1]|=f[i-1][k][1];
			}
		}	
	}	
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		if(mp[a[i]]){
			cout<<"No\n";
			return 0;
		}
		if(a[i]!=-1)mp[a[i]]=i;
		if(mp[b[i]]){
			cout<<"No\n";
			return 0;
		}
		if(b[i]!=-1)mp[b[i]]=i+2*n; 
	}
	f[0][0][1]=1;
	for(int i=1;i<=2*n;i++){
		if(mp[i]){
			rp(i);
			continue;
		}
		int tot=0;
		for(int j=1;j<=n;j++){
			if(a[j]==-1&&b[j]==-1)tot++;
			if(a[j]==-1&&b[j]!=-1)mp2[b[j]]=1;
			if(a[j]!=-1&&b[j]==-1)mp3[a[j]]=1;
		}
		int d=0;
		for(int j=0;j<=2*n;j++)if(f[i-1][j][1])d=1;
		for(int j=0;j<=2*n;j++){
			if(tot&&mp[i+j+1]==0&&i+j+1<=2*n){
				f[i][j][0]|=f[i-1][j][0];
				f[i][j][0]|=d;
			}else if(mp2[i+j+1]){
				f[i][j][0]|=f[i-1][j][0];
				f[i][j][0]|=d;
			}
		}
		for(int j=0;j<i-1;j++){
			if(tot&&mp[i-j-1]==0){
				f[i][j][1]|=f[i-1][j][0];
				f[i][j][1]|=f[i-1][j][1];
			}else if(mp3[i-j-1]){
				f[i][j][1]|=f[i-1][j][0];
				f[i][j][1]|=f[i-1][j][1];
			}
		}
	}
	int ans=0;
	for(int i=0;i<=2*n;i++)ans|=f[2*n][i][1];
	if(ans)cout<<"Yes\n";
	else cout<<"No\n";
	return 0;
}
```

---

### 题解 3：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：Eddie08012026（UID 958228）
- 发布时间：2026-03-12 16:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/jxzmowdr

## 分析

对于一些显然不合法的条件：

1. $a_i\ne -1$，$b_i\ne -1$ 但 $a_i>b_i$。

2. $a_i,b_i$ 除去 $-1$ 后有一个数字出现了不止一遍。

我们认为一个数字在 $a_i$ 或 $b_i$ 中出现即为出现。

注意得到坐电梯的人可以分成多个部分，每一个部分中所有人的 $c_i$ 均相同，这也相当于将电梯楼层分为多个部分。

我们称区间合法表示这个区间是否可以构造合法方案。


这启发我们定义转移方程 $f_i$ 表示 $[1,i]$ 是否可以分成多个合法区间，转移时 $f_i$ 由 $f_j(j<i)$ 转移而来，是否可以转移即需判断 $[j+1,i]$ 区间是否合法。

对于一个部分 $[l,r]$ 合法，当且仅当这个区间长度为偶数且在这个部分中坐电梯的人的 $c_i=\frac{r-l+1}{2}(l\le a_i < b_i\le r)$。

具体判断的时候，检查在区间 $[l,mid]$ 中的 $a$ 所对应的 $b$ 是否等于 $a+\frac{len}{2}$ 或 $b=-1$ 时 $a+\frac{len}{2}$ 是否出现过。

检查区间 $[mid+1,r]$ 中的 $b$ 所对应的 $a$ 时类似。

check 代码：

```cpp
//op[i] 表示 i 这个数字出现于 a[i] 中(1)还是 b[i] 中(2)
bool calc(int l,int r){
	int mid=(l+r)/2,len=r-l+1;
	if(len&1)return 0;
	for(int i=l;i<=mid;i++){
		if(!id[i])continue;
		if(op[i]==1)return 0;
		else {
			if(b[id[i]]!=-1&&b[id[i]]!=i+len/2)return 0;
			if(b[id[i]]==-1&&id[i+len/2])return 0;
		}
	}
	for(int i=mid+1;i<=r;i++){
		if(!id[i])continue;
		if(op[i]==0)return 0;
		else {
			if(a[id[i]]!=-1&&a[id[i]]!=i-len/2)return 0;
			if(a[id[i]]==-1&&id[i-len/2])return 0;
		}
	}
	return 1;
} 
```
## $Code$

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[205],b[205],op[205],id[205];
bool dp[205]; 
bool calc(int l,int r){
	int mid=(l+r)/2,len=r-l+1;
	if(len&1)return 0;
	for(int i=l;i<=mid;i++){
		if(!id[i])continue;
		if(op[i]==1)return 0;
		else {
			if(b[id[i]]!=-1&&b[id[i]]!=i+len/2)return 0;
			if(b[id[i]]==-1&&id[i+len/2])return 0;
		}
	}
	for(int i=mid+1;i<=r;i++){
		if(!id[i])continue;
		if(op[i]==0)return 0;
		else {
			if(a[id[i]]!=-1&&a[id[i]]!=i-len/2)return 0;
			if(a[id[i]]==-1&&id[i-len/2])return 0;
		}
	}
	return 1;
} 
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		if(a[i]!=-1&&id[a[i]]||b[i]!=-1&&id[b[i]]){
			cout<<"No\n";
			return 0;
		} 
		if(a[i]!=-1)op[a[i]]=0,id[a[i]]=i;
		if(b[i]!=-1)op[b[i]]=1,id[b[i]]=i;
	}
	n<<=1;
	dp[0]=1;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=i-1;j++){ 
			dp[i]|=(dp[j]&calc(j+1,i));
		}
	} 
	cout<<(dp[n]?"Yes":"No");
	return 0;
}
```

---

### 题解 4：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：GGapa（UID 597060）
- 发布时间：2024-12-11 10:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wen0ph5w

### [ARC104C] Fair Elevator

https://www.luogu.com.cn/problem/AT_arc104_c

感觉很好想也很好写的 DP 做法，实现方法不太一样。

先把无解的判掉，定义 $F(i)$ 为，考虑前 $i$ 层，最少需要用到多少个 $(-1, -1)$ 使得能够填完，如果 $F(2n) \le cnt$，则合法，反之亦然，其中 $cnt$ 为输入中有多少个 $(-1, -1)$。

借个图，如果一个区间能够合法，其一定如下图所示：

![](https://cdn.luogu.com.cn/upload/image_hosting/sknkas92.png)

那么对于一个区间我们判断它要用多少个 $(-1, -1)$ 就只需要扫一遍看一看有没有符合要求的对即可，转移是背包的转移，代码中为了方便使用了 set，时间复杂度为 $O(n ^ 3 \log n)$，似乎可以做到 $O(n ^ 3)$。

```cpp
#include <bits/stdc++.h>
#define rep(i, a, b) for(int i = (a), stOwxc = (b); i <= stOwxc; i++)
#define per(i, a, b) for(int i = (a), stOwxc = (b); i >= stOwxc; i--)
using namespace std;
using LL = long long;
using VI = vector<int>;

constexpr int INF = 1e9;

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    int n; cin >> n;
    set<pair<int, int>> s;

    int cnt = 0;
    for(int i = 1, x, y; i <= n; i++) {
        cin >> x >> y;
        if(x > y && x != -1 && y != -1) return cout << "No" << '\n', 0;
        if(x == -1 && y == -1) {
            cnt++;
            continue;
        }
        if(s.count({x, y})) return cout << "No" << '\n', 0;
        s.insert({x, y});
    }

    auto check = [&](int r, int j) {
        int l = r - (j + 1) * 2 + 1;

        int ret = 0;
        rep(i, l, r - (j + 1)) 
            if(!s.count({-1, i + j + 1}) && !s.count({i, -1}) && !s.count({i, i + j + 1})) ret++;
        return ret;
    };

    vector<int> F(n * 2 + 1, INF);
    F[0] = 0;
    rep(i, 1, 2 * n) rep(j, 0, i) {
        if(i - (j + 1) * 2 < 0) break;
        F[i] = min(F[i], F[i - (j + 1) * 2] + check(i, j));
    }
    
    cout << (F[2 * n] <= cnt ? "Yes" : "No") << '\n';
    return 0;
}
```

---

### 题解 5：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：Austin0116（UID 760134）
- 发布时间：2026-03-12 16:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vjfdeudj

# 分析
首先我们发现在一个区间 $[r-2 \times len+1,r]$ 中，只要有一个二元组长度确定为 $len$，那么整个区间中的二元组 $[x,y]$ 也就确定了。其中，一个区间 $[l,r]$ 中的二元组 $[x,y]$ 指的是所有满足题意限制区间的 $l \le x \le y \le r$。于是我们考虑 DP。

设 DP 状态为 $f_{i,j}$ 表示是否能够到达当前最后一个区间为 $[i-2 \times j+1,i]$，且其中一个二元组的长度为 $j$。

转移方程就是： 

$$f_{i,j}=check([i,i-2 \times j]) \times \max_{k=1}^{\frac{i- 2 \times j}{2}} f_{i-2 \times j,k}$$

其中，$check([l,r])$ 表示这段区间是否合法，合法就是 $1$，否则为 $0$。这个函数可以在 $O(n)$ 的时间中做到，详见代码。

时间复杂度 $O(n^3)$。
# 代码
```cpp
#include <cstdio>
#include <bitset>
#define N 105
using namespace std;
int n,a[N],b[N],c[N<<1];
bitset<N<<1> f[N<<1];
inline void ck(int x){
	if(~x&&c[x]){
		puts("No");
		exit(0);
	}
}
bool fl;
inline bool check(int x,int y){//判断区间是否合法
	for(int i=x-y+1;i<=x;i++) if(c[i]==1) return 0;
	for(int i=x-(y<<1)+1;i<=x-y;i++) if(c[i]==2) return 0;
	int cnt=0;
	for(int i=x-(y<<1)+1;i<=x-y;i++) if(!c[i]&&!c[i+y]) cnt++;
	for(int i=1;i<=n;i++){
		if(~a[i]&&!(~b[i])&&a[i]<=x-y&&a[i]>x-(y<<1)&&c[a[i]+y]==2) return 0;
		else if(~b[i]&&!(~a[i])&&b[i]<=x&&b[i]>x-y&&c[b[i]-y]==1) return 0;
		else if(~a[i]&&~b[i]&&((a[i]>x-(y<<1)&&a[i]<=x-y)||(b[i]<=x&&b[i]>x-y))&&b[i]-a[i]!=y) return 0;
	} 
	return 1;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d%d",&a[i],&b[i]);
		ck(a[i]),ck(b[i]);//特判一些特殊情况
		if(~a[i]&&~b[i]&&a[i]>=b[i]){
			puts("No");
			exit(0);
		}
		if(~a[i]) c[a[i]]=1;
		if(~b[i]) c[b[i]]=2;
	}
	for(int i=1;i<=(n<<1);i++) for(int j=1;j<=(i>>1);j++) if(check(i,j)){//dp转移
		if(i-(j<<1)) for(int k=1;k<=((i-(j<<1))>>1);k++) f[i][j]=f[i][j]|f[i-(j<<1)][k];
		else f[i][j]=1;
	} 
	for(int i=1;i<=n;i++) fl|=f[n<<1][i];//最后统计答案
	if(fl) puts("Yes");
	else puts("No");
	return 0;
}
```

---

### 题解 6：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：StarRoam（UID 541499）
- 发布时间：2025-03-03 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0cru8xqw

我们前面现将诸如 $a_i \ge b_i$ 以及一个位置不止出现了一次的方案特判不合法。

我们记 $f_i$ 表示：前 $i$ 层是否合法。

有：

$$f_i=\exist \ \ f_{j} \ \ and \ \ calc(j+1,i)  $$

对与一个合法的方案，$i$ 与 $j$ 一定是偶数，且容易发现对于 $[j+1,i]$ 这一个区间，上电梯的人一定是在 $[j+1,mid]$，否则一定可以拆成类似的两个区间。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=1e2+5;
int n,a[N],b[N];
int num[N<<1],cnt[N<<1];
bool f[N<<1];
bool calc(int l,int r){
	int mid=(l+r)>>1;
	for(int i=l;i<=r;i++)
	{
		if(num[i]<0&&a[-num[i]]!=-1&&a[-num[i]]<l) return false;
		if(num[i]>0&&b[num[i]]!=-1&&b[num[i]]>r) return false;
	}
	int len=(r-l+1)>>1;
	for(int i=l;i<=l+len-1;i++)
	{
		if(num[i]<0) return false;
		if(num[i]>0&&num[i+len]<0&&num[i+len]+num[i]!=0) return false;
	}
	return true;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i]>>b[i];
		if(a[i]!=-1&&b[i]!=-1&&a[i]>=b[i]){
			cout<<"No";
			return 0;
		}
		if(a[i]!=-1) num[a[i]]=i,cnt[a[i]]++;
		if(b[i]!=-1) num[b[i]]=-i,cnt[b[i]]++;
	}
	n<<=1;
	for(int i=1;i<=n;i++)
	{
		if(cnt[i]>1){
			cout<<"No";
			return 0;
		}
	}
	f[0]=true;
	for(int i=2;i<=n;i+=2)
	{
		for(int j=0;j<i;j+=2)
			f[i]|=(f[j]&calc(j+1,i));
	}
	if(f[n]==true) cout<<"Yes";
	else cout<<"No";
	return 0;
}
```

---

### 题解 7：[ARC104C] Fair Elevator 题解

- 作者：肖翔（UID 471529）
- 发布时间：2023-06-30 17:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yihzlztd

这题有点神，反正我对这种布尔值的动态规划一般都想不到。

首先当然保证输入合法，即每个位置只能有一个人上或下。

考虑构造一个方案，但是限制很多，做起来十分繁琐。

注意到题目只要求判断是否合法。

然后根据套路，考虑 $ dp_{i} $ 表示 $ [1,i] $ 的楼层是否可以合法。

转移比较好想，可参见 @james1BadCreeper 的博客

即枚举最后一个区间与前面区间的断点，判断前面的区间是否合法与最后一个区间是否合法。

重点落在了判断最后一个区间是否合法上。

先把代码给出，给一个写起来清晰点的做法。

（输入部分比较冗杂，为了大致的美观单独分了一个函数）


```cpp
#include<bits/stdc++.h>
using namespace std;
bool dp[1050];
const int maxn=205;
int n;int a[maxn],b[maxn];
int wh[maxn],p[maxn];
inline void init(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d%d",&a[i],&b[i]);
		if(a[i]!=-1&&b[i]!=-1&&a[i]>=b[i]){
			puts("No");
			exit(0);
		}
		if(a[i]!=-1){
			if(p[a[i]]){
				puts("No");
				exit(0);
			}
			else p[a[i]]=i;
		}
		if(b[i]!=-1){
			if(p[b[i]]){
				puts("No");
				exit(0);
			}
			else p[b[i]]=i;
		}
	}
}

inline bool cal(int l,int r){
	int mid=(r-l+1)>>1;
	for(int i=l,j=l+mid;j<=r;i++,j++){
		if(p[i]&&p[j]&&p[i]!=p[j])return 0;	
		if(p[i]&&b[p[i]]==i)return 0;
		if(p[j]&&a[p[j]]==j)return 0;
	}
	return 1;
}
int main(){
	init();
	dp[0]=1;dp[1]=0;
	for(int i=2;i<=n*2;i++){
		for(int j=i-2;j>=0;j-=2){
			if(dp[j]&&cal(j+1,i)){
				dp[i]=1;
				break;
			}
		}
	}
	if(dp[2*n])puts("Yes");
	else puts("No");
	return 0;
}
```

在输入的同时，先标记好每一个位置已经被谁占了。

若 $ p_{i}=j $，则说明第 $ i $ 层楼被 $ j $ 这个人上电梯或下电梯用了。
 
并在此时顺便处理了显然不合法的情况。

到了 $ cal(l,r) $ 的时候，用了其他大佬在题解里提到的结论：这一个区间里的人乘坐距离都相同。则对于区间里的每个人 $ x $， 应当满足他一定能乘坐到 $x+k$，即 $ x $  转移到  $ x+k $ 这个操作是合法的。我们枚举了区间左右边界，可以确定  $ k=(r-l+1)/2 $
 
实现，类似归并排序，用两个指针 $i,j$ 扫过去，以 $i$ 指代 $x$，以 $j$ 指代 $i+k$。不合法情况有三:
 
 + 对于某个 $ x $，$ x+k $ 已经被使用过了，且在 $ x+k $ 处的不是他 
 
 + 某个人在前半段下电梯
 
 + 某个人在后半段上电梯
 
第一种是因为上面的推理，后两种显然无法保证人在区间里面。
 
（如果人在后半段才上电梯却仍可以在区间里，那么这个区间一定可以按照这个人为界，划分为前后两个更小的区间。）
 
 对应着代码里的三个判断并返回 $0$



最后判断一下 $dp_{2n}$ 就做完了。

思考题：可以发现把 init 里的第一个特判删了也不影响结果（所以上面没提），为什么？   （答案在 cal 后面两个不合法情况里）

---

### 题解 8：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：fragile_cym（UID 532458）
- 发布时间：2026-09-28 22:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gu4yr9fn

[AC 记录](https://atcoder.jp/contests/arc104/submissions/79613381)

# 题目大意
现在有不完整的 $n$ 对数 $(a_i,b_i)$，能否将空缺的部分（输入中标记为 $-1$）填上合适的数，使得新的 $n$ 对数满足以下条件：
- 所有的 $a_i$ 与 $b_i$ 组成的集合恰好为 $1 \sim 2n$。
- $a_i < b_i$。
- 任意两个有交集的区间 $[a_i,b_i]$ 长度相同。

若有解，输出 `Yes`，否则输出 `No`。

# 分析
假设 $a_1 = 1,b_1 = x$，那么不可能有 $b_i \in [1,x]$，所以其中的所有值都用 $a_i$ 填充，这些 $a_i$ 对应的 $b_i$ 也依次在 $[x+1,2x-2]$ 中，也就是说区间 $[1,2x-2]$ 对应的数的形式如下：
$$ a_{val_1},a_{val_2},\cdots,a_{val_{x-1}},b_{val_1},b_{val_2},\cdots,b_{val_{x-1}}$$

也就是说，我们可以将 $[1,2n]$ 分成若干个上述形式的块，可以考虑用 DP 实现。

$f_i$ 表示前 $i$ 个数是否可以分成若干个上述形式的块，那么转移只需枚举最后一个块的长度，然后判断中间是否可以构成一个符合形式的块即可。

接下来问题在于如何判断区间 $[L,R]$ 是否合法，首先 $R-L+1$ 一定是偶数，令 $mid = \frac{L+R-1}{2}$，然后对于 $[L,mid]$ 中的每个位置 $x$，必须满足以下条件：
- 没有任何 $b_i = x$。
- 不能有大于一个 $a_i = x$。
- 如果有 $a_i = x$，那么 $b_i = x+\frac{R-L+1}{2}$（或不存在）且没有任何 $a_i,b_i$ 等于 $x+\frac{R-L+1}{2}$。

相应地，对于 $[mid+1,R]$ 中的每个位置 $x$，满足以下条件：
- 没有任何 $a_i = x$。
- 不能有大于一个 $b_i = x$。
- 如果有 $b_i = x$，那么 $a_i = x-\frac{R-L+1}{2}$（或不存在）且没有任何 $a_i,b_i$ 等于 $x-\frac{R-L+1}{2}$。

第二项可以移到开始时判断，只要有重复的就直接设为无解。

判断的复杂度是 $O(n)$ 的，所以 DP 的总复杂度为 $O(n^3)$。

# AC 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N = 210;
int n,a[N],b[N];

int id[N];
bool f[N];

int main(){
	cin>>n;
	f[0] = 1;
	for(int i = 1;i <= n;i++){
		cin>>a[i]>>b[i];
		if(a[i]!=-1){
			if(id[a[i]]) f[0] = 0;
			id[a[i]] = i;
		}
		if(b[i]!=-1){
			if(id[b[i]]) f[0] = 0;
			id[b[i]] = i;
		}
	}
	
	for(int i = 2;i <= n*2;i+=2){
		for(int k = 2;k <= i;k+=2){
			if(!f[i-k])continue;
			bool flag = 1;
			for(int pos = i-k+1;pos <= i-k/2;pos++){
				if(id[pos]){
					if(a[id[pos]]==pos){
						if(b[id[pos]]==-1){
							if(id[pos+k/2]) flag = 0;
						}
						else{
							if(b[id[pos]]!=pos+k/2) flag = 0;
						}
					}
					else{
						flag = 0;
					}
				}
			}
			for(int pos = i-k/2+1;pos <= i;pos++){
				if(id[pos]){
					if(b[id[pos]]==pos){
						if(a[id[pos]]==-1){
							if(id[pos-k/2]) flag = 0;
						}
						else{
							if(a[id[pos]]!=pos-k/2) flag = 0;
						}
					}
					else{
						flag = 0;
					}
				}
			}
			if(flag) f[i] |= f[i-k];
		}
	}
	cout<<(f[n*2]?"Yes":"No");
}
```

---

### 题解 9：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-09-28 13:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lqqp1862

根据题意，我们发现一种合法的方式一定是有若干个不交的段，每段内都是左一半分别对应右一半，数据范围又比较小，于是直接大力 dp。  
令 $dp_i$ 表示前 $i$ 个有没有合法方案，转移枚举上面所提到的一段，扫一遍去判断是否合法即可。  
时间复杂度 $O(n^3)$。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uni unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(string s){for(char c:s)putchar(c);}
int St[100],Top;
void write(int x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
void write(ll x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
int n,a[110],b[110],p[210];
bool dp[210];
bool check(int l,int r)
{
    int mid=(l+r)>>1;
    for(int i=l;i<=r;++i)
    {
        if(p[i]>0&&b[p[i]]!=-1&&b[p[i]]>r)return false;
        if(p[i]<0&&a[-p[i]]!=-1&&a[-p[i]]<l)return false;
    }
    for(int i=l;i<=mid;++i)if(p[i]<0)return false;
    for(int i=mid+1;i<=r;++i)if(p[i]>0)return false;
    for(int i=l;i<=mid;++i)if(p[i]!=0&&p[i-l+1+mid]!=0&&p[i]+p[i-l+1+mid]!=0)return false;
    return true;
}
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    n=read();
    for(int i=1;i<=n;++i)
    {
        a[i]=read(),b[i]=read();
        if(a[i]!=-1)
        {
            if(p[a[i]]!=0)
            {
                write("No");
                return 0;
            }
            p[a[i]]=i;
        }
        if(b[i]!=-1)
        {
            if(p[b[i]]!=0)
            {
                write("No");
                return 0;
            }
            p[b[i]]=-i;
        }
        if(a[i]!=-1&&b[i]!=-1&&a[i]>b[i])
        {
            write("No");
            return 0;
        }
    }
    dp[0]=1;
    for(int i=0;i<=2*n;++i)
    {
        if(!dp[i])continue;
        for(int j=i+2;j<=2*n;j+=2)if(check(i+1,j))dp[j]=1;
    }
    write(dp[2*n]?"Yes":"No");
    return 0;
}
```

---

### 题解 10：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：少女樂隊（UID 1601338）
- 发布时间：2025-04-07 16:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ajsirxri

来考古了，发现题解区好多大佬的题解不适合像我这样的新手宝宝，于是来发一篇适合新手的题解。

在拿到题之后，我们通常会开始模拟一些样例，争取得到一些性质，并想想类似于能不能贪心之类的。

所以不难发现：转化为区间问题，一个满足题意的区间应该是形如这样的：

![形如这样的](https://cdn.luogu.com.cn/upload/image_hosting/7wq7r8nz.png)

写成形式化的就是：

原区间由若干个小区间首尾连接而成，每个小区间 $[l,r]$ 的长度为偶数，且包含若干个区间，分别为 $[l, l + (r - l + 1) / 2],[l + 1, l + 1 + (r - l + 1 / 2)] \ldots [l + (r - l + 1) / 2 - 1, r]$。也就是若干个长度相等的区间顺次排开。

我们得到了一个性质，那么怎么入手这个题本身呢？我们观察题本身，是个判定性问题，再观察数据范围，$n \leq 100$。先想想贪，发现不对，因为有些 $(-1,-1),(a,-1),(-1,b)$ 可以有多种取法（可能会把 Yes 判成 No）。

所以再考虑动规，按照我的习惯，先把最终的答案表示出来，从而得出状态设计。$f_i$ 表示到第 $i$ 个坐标时，是否有解，最终答案就是 $f_{2n}$。考虑是否可以转移，发现转移可以接受 $O(n^2)$ 的复杂度，优势在我！

发现我们之所以要动态规划，为了解决贪心多种取法的问题，所以其实我们在转移的时候就是尝试所有的取法即可。具体来说，我们可以尝试从 $f_j$ 来转移，如果 $f_{j-1}=true$ 且 $[j,i]$ 合法，就可以转移。那么剩下的问题就是判 $[j,i]$ 是否合法了。

判断一个区间是否合法，其实就是判断这个区间中的每个小区间是否合法就行了。一共有几种情况：

- 左右端点都没有要求：直接就行了，因为可以连在一起。
- 对左端点或者右端点有要求，但是对另一个端点没有要求：只要这个端点并没有 $(a,b)$ 式的连接（它是一个 $(-1,b)$ 或者 $(a,-1)$ 就可以。
- 对于左右端点都有要求：两个端点正好配成一对。

然后就做完了，不懂的请看代码和注释。\
注意对于 $(a,-1)$ 类型的限制，$a$ 只能放在左端点上，需要判一下。$(-1,b)$ 的同理。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define For(i, j, k) for (int i = j; i <= k; ++ i)
#define Rof(i, j, k) for (int i = j; i >= k; -- i)
#define ll long long
#define db double
#define vi vector<int>
#define pb push_back
#define pii pair<int, int>
#define mkp make_pair

const int N = 210;

int n, a[N], b[N], mp[N], lk[N];
bool dp[N] = {false};
int st[N];
// lk 表示配对，st 表示有没有要求 

int main() {
	ios::sync_with_stdio(false);
	cin.tie(NULL), cout.tie(NULL);

	cin >> n;
	int m = n * 2;
	memset(lk, -1, sizeof(lk));
	For (i, 1, n) {
		cin >> a[i] >> b[i];
		if (a[i] >= b[i] && b[i] != -1) { // 特判无解 
			cout << "No\n";
			return 0;
		}
		if (mp[a[i]]) { // 特判无解 
			cout << "No\n";
			return 0;
		}
		if (mp[b[i]]) { // 特判无解 
			cout << "No\n"; 
			return 0;
		}
		if (a[i] == -1 && b[i] == -1) { continue; }
		if (a[i] != -1 && b[i] != -1) {
			lk[a[i]] = b[i];
			lk[b[i]] = a[i];
			st[a[i]] = st[b[i]] = 3;
		}
		if (a[i] != -1 && b[i] == -1) {
			st[a[i]] = 1;
		} 
		if (a[i] == -1 && b[i] != -1) {
			st[b[i]] = 2;
		}
		
		if (a[i] != -1) { mp[a[i]] ++ ;}
		if (b[i] != -1) { mp[b[i]] ++ ;}
	}
	
	dp[0] = 1;
	For (i, 1, m) {
		bool flg = false;
		For (j, 1, i - 1) {
			if (!dp[j - 1] || (i - j + 1) % 2) { continue; }
			// 可以发现，长度如果不是偶数，一定无解 
			bool flg2 = true;
			For (k, 1, (i - j + 1) / 2) {
				int p1 = j + k - 1, p2 = j + (i - j + 1) / 2 + k - 1;
				// 判断小区间 [p1, p2] 是否能匹配 
				if (!st[p1] && !st[p2]) { // 都没有要求 
					continue;
				}
				if (!st[p1] && st[p2] && lk[p2] == -1 && st[p2] == 2) { // 左端点有要求 
					continue;
				}
				if (!st[p2] && st[p1] && lk[p1] == -1 && st[p1] == 1) { // 右端点有要求 
					continue;
				}
				if (st[p1] && st[p2] && lk[p1] == p2) { // 两个都有要求 
					continue;
				}
				flg2 = false; 
				break;
			} 
			if (flg2) {
				flg = true;
				break;
			}
		}
		dp[i] = flg;
	}
	cout << (dp[m] ? "Yes\n" : "No\n") << '\n';

	return 0;     
}

```

复杂度 $O(n^3)$。

---

### 题解 11：【题解】[ARC104C] Fair Elevator

- 作者：Starrykiller（UID 235125）
- 发布时间：2024-04-07 18:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/57ka1esy

**这是一篇非 dp 的题解。** 但是在本题的数据上表现不劣于 dp。

约定：本篇题解中，区间 $[l,r]$ 的**长度**定义为 $r-l+1$。

首先我们可以观察到一些性质。

若有解，则一组**两两相交**的区间族是这样的：

$$[l,r],[l+1,r+1],\cdots,[l+k,r+k]$$

其中 $l+k\lt r\implies 0\le k\le r-l-1$。

题目中给定了每个位置的限制（只能做左端点，只能做右端点，或者左右端点均可）。注意到对于每个位置而言，限制很多，所以合法的状态是很少的，我们可以直接搜索。

具体地说，首先判掉无解的情况。然后依次考虑 $i=1,2,\cdots,2n$，若 $i$ 没有被使用，则尝试让 $i$ 作为左端点，枚举右端点 $r$，若 $[i,r]$ 加入后合法，就继续向下搜索。

更为具体地，我们定义一个数组 $a$，$a_i$ 表示覆盖 $i$ 位置的区间的长度值（特别地，$a_i=0$ 表示没有要求）。加入 $[l,r]$ 后合法，当且仅当 $\forall i\in [l,r]$，$a_i=0$ 或 $a_i=r-l+1$。若加入 $[l,r]$ 后合法，我们就修改 $a$ 数组后继续向下搜索，回溯时撤销修改。

本题细节还是比较多的，需要仔细考虑。特别感谢 **skz** 的 debug。

[My implemention](https://atcoder.jp/contests/arc104/submissions/52143133)。写得可能比较丑陋，谨慎参考。

---

### 题解 12：[ARC104C] Fair Elevator 题解

- 作者：User_Unauthorized（UID 746760）
- 发布时间：2023-11-02 21:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/whs4lddc

## 题意

有 $N$ 个区间 $[a_i,b_i](a_i<b_i)$，都是 $[1,2n]$ 内的整数且互不相同（$a_i\ne b_j,a_i\ne a_j,b_i\ne b_j$）。

现在给定一些 $a$ 和 $b$ 的值，剩下不知道的用 $-1$ 表示。问是否存在一种替换掉 $-1$ 的方案，使得：若两个区间**有交**，那么它们**长度相等**。

即 $\forall i,j,[a_i,b_i]\cap[a_j,b_j]\ne \varnothing\Rightarrow b_i-a_i=b_j-a_j$。

$N\le 100$。

## 题解

首先特判掉一些一定无解的情况，例如 $\exist i \neq j, a_i = a_j$，$a_i \ge b_i$ 等等。

可以发现若存在区间 $[l, r]$，设 $L = r - l$，那么对于任意 $l \ge i < r$，一定有区间 $[i, i + L]$ 存在。即整个区间 $[l, r + L - 1]$ 内的子区间内的元素都会被钦定值并且合法。

可以发现考察一个区间 $[l, r]$ 能否合法存在的复杂度为 $\mathcal{O}(N)$ 的。由于 $N$ 很小，故我们可以以 $\mathcal{O}(N^3)$ 处理出所有可以被钦定合法的区间。

根据上述分析，可以发现被钦定合法的区间一定补交，因此若一个区间没有被钦定合法，我们可以枚举其中的一个断点并判断左右两个区间是否可以合法，进而实现转移，复杂度为 $\mathcal{O}(N^3)$。

## Code

```cpp
#include <bits/stdc++.h>

typedef int valueType;
typedef std::vector<valueType> ValueVector;
typedef std::vector<bool> bitset;
typedef std::vector<bitset> BitMatrix;

bool check(valueType N, ValueVector A, ValueVector B) {
    bitset exist(2 * N + 1, false);

    for (valueType i = 1; i <= N; ++i) {
        if (A[i] != -1 && B[i] != -1 && A[i] >= B[i])
            return false;

        if (A[i] != -1) {
            if (exist[A[i]])
                return false;

            exist[A[i]] = true;
        }

        if (B[i] != -1) {
            if (exist[B[i]])
                return false;

            exist[B[i]] = true;
        }
    }

    return true;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);

    valueType N;

    std::cin >> N;

    valueType const M = 2 * N;

    ValueVector A(N + 1), B(N + 1);

    for (valueType i = 1; i <= N; ++i)
        std::cin >> A[i] >> B[i];

    if (!check(N, A, B)) {
        std::cout << "No" << std::endl;

        return 0;
    }

    ValueVector left(M + 1, -1), right(M + 1, -1), belong(M + 1, -1);
    bitset exist(M + 1, false);

    for (valueType i = 1; i <= N; ++i) {
        if (A[i] != -1) {
            right[A[i]] = B[i];
            exist[A[i]] = true;
            belong[A[i]] = i;
        }

        if (B[i] != -1) {
            left[B[i]] = A[i];
            exist[B[i]] = true;
            belong[B[i]] = i;
        }
    }

    BitMatrix F(M + 1, bitset(M + 1, false));

    for (valueType l = 1; l <= M; ++l) {
        for (valueType r = l + 1; r <= M; ++r) {
            valueType len = r - l;

            if (r + len - 1 > M)
                continue;

            bool ok = true;

            for (valueType i = l; i < r && ok; ++i) {
                if (right[i] != -1 && right[i] != i + len)
                    ok = false;

                if (left[i + len] != -1 && left[i + len] != i)
                    ok = false;

                if (exist[i] && exist[i + len] && belong[i] != belong[i + len])
                    ok = false;
            }

            if (ok)
                F[l][r + len - 1] = true;
        }
    }

    for (valueType len = 1; len <= M; ++len) {
        for (valueType l = 1; l + len <= M; ++l) {
            valueType const r = l + len;

            for (valueType mid = l + 1; mid < r; ++mid) {
                if (F[l][mid] && F[mid + 1][r]) {
                    F[l][r] = true;

                    break;
                }
            }
        }
    }

    if (F[1][M])
        std::cout << "Yes" << std::endl;
    else
        std::cout << "No" << std::endl;
}
```

---

### 题解 13：ARC104C 题解

- 作者：henrytb（UID 76156）
- 发布时间：2023-01-29 09:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tvb9s56x

这个题数据范围告诉我们是 dp。然后就是发现性质了。。。

经过观察发现，对于一段有交的东西，一定长成这样的形状：

![此处应有图](https://cdn.luogu.com.cn/upload/image_hosting/sknkas92.png)

这个是怎么发现的呢？考虑从边角开始看这个东西长什么样。假如说以 $1$ 为左端点的区间长得很长，那么以他中间的为左端点的首先不能被包含，然后还得长得和以 $1$ 为左端点的这个一样长。那就只能长成这样了。然后断掉之后，下一个又是一个完全一样的子问题，这样就可以预处理一下可以做到这个程度的区间们，然后直接 dp。

我蠢了，写了个区间 dp。事实上直接平方的一维 dp 就行了。

```cpp
#include <bits/stdc++.h>
#define rep(i, a, b) for (int i = (a); i <= (b); ++i)
#define per(i, a, b) for (int i = (a); i >= (b); --i)
using namespace std;
const int N = 105;
int n, a[N], b[N];
int f[N << 1], id[N << 1];
bool valid[N << 1][N << 1];
bool dp[N << 1][N << 1];
inline bool calc(int l, int r) {
    if ((r - l + 1) & 1) return 0;
    int ned = (r - l + 1) >> 1;
    rep(i, l, l + ned - 1) {
        if (f[i] && f[i] != 1) return 0;
        if (f[i + ned] && f[i + ned] != 2) return 0;
        if (f[i] && f[i + ned] && id[i] != id[i + ned]) return 0;
        if (f[i] && (~b[id[i]]) && b[id[i]] != i + ned) return 0;
        if (f[i + ned] && (~a[id[i + ned]]) && a[id[i + ned]] != i) return 0;
    }
    return 1;
}
int main() {
    scanf("%d", &n);
    rep(i, 1, n) {
        scanf("%d%d", &a[i], &b[i]);
        if ((~a[i]) && (~b[i]) && a[i] >= b[i]) { puts("No"); return 0; }
        if (~a[i]) {
            if (f[a[i]]) { puts("No"); return 0; }
            f[a[i]] = 1, id[a[i]] = i;
        }
        if (~b[i]) {
            if (f[b[i]]) { puts("No"); return 0; }
            f[b[i]] = 2, id[b[i]] = i;
        }
    }
    rep(i, 1, n + n) rep(j, i + 1, n + n) valid[i][j] = calc(i, j);
    rep(len, 2, n + n) if (len & 1 ^ 1) {
        rep(i, 1, n + n - len + 1) {
            int j = i + len - 1;
            if (len == 2) dp[i][j] = valid[i][j];
            else {
                dp[i][j] = valid[i][j];
                rep(k, i + 1, j - 2) if ((k - i) & 1) {
                    dp[i][j] |= (dp[i][k] & valid[k + 1][j]);
                }
            }
        }
    }
    puts(dp[1][n + n] ? "Yes" : "No");
    return 0;
}
```

---

### 题解 14：arc104C

- 作者：Liyunze123（UID 816821）
- 发布时间：2025-03-15 16:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uks9inue

# 题解
考虑 $f_i$ 表示前 $i$ 层是否满足条件。首先，若第 $i$ 层是某人上，那肯定不对。所以，枚举这层是某人下的情况。

考虑这个人在哪一层上的。设为 $i-L$ 层。那 $i-2L+1$ 到 $i$ 的上下情况就确定了，前半段全是上，后半段全是下，就连后半段下的顺序和上的一样。判断是否合法即可。
# 几个可能会被质疑的点澄清
## 后半段有上时也可能最终合法
举一个例子。$i=6,L=3$，此时第 $5$ 层是上，则第 $8$ 层下。考虑 $f_8$，这种情况会被转移到。
## 第 $i$ 层下的那个人不在第 $i-L$ 层上
可证无论如何判断函数返回 `false`。
# 代码
```
#include<bits/stdc++.h>
using namespace std;
int n,a[110],b[110],cnt[210],p[210],f[210];
int g(int l,int r){
	for(int w=l;w<=r;w++)if(p[w]<0&&a[-p[w]]!=-1&&a[-p[w]]<l||p[w]>0&&b[p[w]]>r)return 0;
	int h=(r-l+1)/2;
	for(int w=l;w<=l+h-1;w++)if(p[w]<0||p[w+h]>0||p[w]&&p[w+h]&&p[w]+p[w+h])return 0;
	return 1;
}
int main(){
	scanf("%d",&n);
	for(int w=1;w<=n;w++){
		scanf("%d%d",&a[w],&b[w]);
		if(b[w]!=-1&&a[w]>b[w]){printf("No");return 0;}
		if(a[w]!=-1)cnt[a[w]]++,p[a[w]]=w;
		if(b[w]!=-1)cnt[b[w]]++,p[b[w]]=-w;
	}
	n*=2,f[0]=1;
	for(int w=1;w<=n;w++)if(cnt[w]>1){printf("No");return 0;}
	for(int w=1;w<=n;w++)for(int x=1;x<w;x++)if((w-x+1)%2==0&&f[x-1])f[w]|=g(x,w);
	printf("%s",((f[n])?"Yes":"No"));
	return 0;
}
```

---

### 题解 15：题解：AT_arc104_c [ARC104C] Fair Elevator

- 作者：nekoboy（UID 1399785）
- 发布时间：2024-09-13 19:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v4e8gxcp

考虑数轴上连续的一段区间 $[l, r]$，记 $L = r - l + 1$，若该区间内能够满足条件，则显然有：

  * $2 \mid L$。
  * $[i, i + \frac{L}{2}]$ 可以存在于区间集合中。
  * 输入可能多点重合。
  * 若有区间 $[l, ?]$ 或 $[?, r]$，注意不能组成 $[l, r]$。

对于每个人，检查是否存在矛盾：
   
   *   如果 $A_i$ 和 $B_i$ 都存在，且 $A_i \geq B_i$，则不符合题意。
   *   如果 $A_i$ 或 $B_i$ 为 $-1$，进行特殊处理。

需要处理的特判

  *  处理 $A_i $ 或 $B_i $ 缺失的情况，将在电梯中的位置分别设置电梯的最高楼层或空。
  *  处理 $A_i$ 或 $B_i$ 已经被记录过情况，表明有人在这一层上下电梯，不符合题意。

### 代码：
``` cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair<int, int>

using namespace std;

const int N = 2e2 + 1; 
int n, mat[N], f[N], vls[N]; 

inline int check(int l, int r)
{
	int stp = r - l + 1 >> 1; 
	for(int i = l, j; (j = i + stp) <= r; i ++) {
		bool it = 1 <= mat[i] && mat[i] <= n << 1;
		bool jt = 1 <= mat[j] && mat[j] <= n << 1;
		if(mat[i] == -1 || (it && mat[i] ^ j)
		|| mat[j] == (n << 1 | 1) || (jt && mat[j] ^ i)
		|| (!it && !jt && mat[i] && mat[j])) 
		{ return false; }
	}

	return true; 
}

int main()
{
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 

	cin >> n; 
	for(int i = 1, a, b; i <= n; i ++) {
		cin >> a >> b; 
		if(~a && ~b && a >= b) {
			cout << "No" << endl; 
			return 0; 
		}
		if (~a && ~b) {
			mat[a] = b;
			mat[b] = a;
		} else if(~a) { mat[a] = n << 1 | 1; }
		else if(~b) { mat[b] = -1; }

		if(~a) {
			if(vls[a]) { 
				cout << "No"; 
				return 0; 
			} vls[a] = true; 
		}
		if(~b) {
			if(vls[b]) { 
				cout << "No"; 
				return 0; 
			} vls[b] = true; 
		}
	}

	f[0] = true; 
	for(int i = 2; i <= n << 1; i += 2) {
		for(int j = 0; j < i && not f[i]; j += 2)
		{ f[i] = f[j] && check(j + 1, i); }
	}

	cout << (f[n << 1] ? "Yes" : "No") << endl; 

	return 0;
}
```

---

