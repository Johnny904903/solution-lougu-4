# AT_abc354_e [ABC354E] Remove Pairs

- 难度：提高+/省选−（difficulty=4）
- 标签：状态合并
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc354_e

## 题目描述

高桥君和青木君用 $N$ 张卡牌进行一场游戏。第 $i$ 张卡牌的正面写有 $A_i$，背面写有 $B_i$。一开始，场上摆放着 $N$ 张卡牌，高桥君先手，二人轮流进行如下操作：

- 从场上的卡牌中选择一对卡牌，这对卡牌要么正面数字相同，要么背面数字相同，然后将这两张卡牌从场上移除。如果不存在这样的卡牌对，则无法进行操作。

无法进行操作的一方判负，另一方获胜。当两人都采取最优策略时，请判断谁会获胜。

## 输入格式

输入以如下格式从标准输入给出。

> $N$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_N$ $B_N$

## 输出格式

当高桥君获胜时输出 `Takahashi`，青木君获胜时输出 `Aoki`。

## 样例

### 样例输入 #1

```text
5
1 9
2 5
4 9
1 4
2 5
```

### 样例输出 #1

```text
Aoki
```

### 样例输入 #2

```text
9
3 2
1 7
4 1
1 8
5 2
9 8
2 1
6 8
5 2
```

### 样例输出 #2

```text
Takahashi
```

## 提示

## 限制条件

- $1 \leq N \leq 18$
- $1 \leq A_i, B_i \leq 10^9$
- 输入均为整数。

## 样例解释 1

若高桥君第一次移除的是第 1 张和第 3 张卡牌：青木君可以移除第 2 张和第 5 张卡牌并获胜。  
若高桥君第一次移除的是第 1 张和第 4 张卡牌：青木君可以移除第 2 张和第 5 张卡牌并获胜。  
若高桥君第一次移除的是第 2 张和第 5 张卡牌：青木君可以移除第 1 张和第 3 张卡牌并获胜。  
高桥君第一次能移除的卡牌组合只有上述 3 种，无论他如何选择，青木君都能获胜，因此答案为青木君。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：wangbinfeng（UID 387009）
- 发布时间：2024-05-19 14:02
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/yhce062e

[![](https://img.shields.io/badge/题目-AT__abc354__e_[ABC354E]_Remove_Pairs-green)
![](https://img.shields.io/badge/难度-提高+/省选−-blue)
![](https://img.shields.io/badge/考点-状态压缩_DP（bitDP）-red)
![](https://img.shields.io/badge/题型-传统题-yellow)](https://www.luogu.com.cn/problem/AT_abc354_e)
[![](https://img.shields.io/badge/作者-wangbinfeng(387009)-purple)](https://www.luogu.com.cn/user/387009)

------------
首先，观察到 $n\le18$，可以推测应当使用状态压缩 DP。
> 状态压缩 DP，一般简称状压 DP，主要原理是用二进制（或其他进制，但二进制使用最多）的每一位表示对应状态。如果不会可以先去做模板题[ P2704 [NOI2001] 炮兵阵地](https://www.luogu.com.cn/problem/P2704)。
>
> 本题的状态用二进制保存，因此你也应当对二进制位运算相当熟练。最低应当保证[这篇文章](https://www.luogu.com.cn/article/ya6zj32i)中所有操作都了解原理并可以熟练打出最少一种方法。

令 $f_S\left(S\in[0,2^n-1]\right)$ 表示当前状态为 $S$ 时先手（`Takahashi`）是否能赢。
>令 $S=\left(\overline{x_mx_{m-1}\dots x_2x_1}\right)_2$，对于 $\forall i\in[1,m]$，$\begin{cases}
   不可以选\;i &\text{if } x_i=0 \\
  还可以选\;i &\text{if } x_i=1
\end{cases}$。

对于每个状态，暴力尝试选哪两张牌。对于这个状态，只需要有一个先手**不能赢**的状态可以转移过来，就说明这个状态先手**可以赢**（因为可以多一次选择，胜负逆转）。

$f_{2^n-1}$ 即为答案。时间复杂度为 $\Theta\left(2^nn^2\right)$。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=18;
int popcnt(int x){//统计二进制中 1 的个数
	int ret=0;
	for(;x;x&=x-1)ret++;
	return ret;
}
int n;
vector<pair<int,int>>dat;
bitset<(1<<maxn)|9>f;//DP 数组
signed main(){
    cin>>n;
    for(int i=1,a,b;i<=n;i++)cin>>a>>b,dat.push_back({a,b});
	for(int s=0;s<(1<<n);s++)if(popcnt(s)>=2){
		for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)
			if(((s>>i)&1)&&((s>>j)&1)&&(dat[i].first==dat[j].first||dat[i].second==dat[j].second))//判断是否可以转移
				f[s]=f[s]|~f[s^(1<<i)^(1<<j)];//转移
	}cout<<(f[(1<<n)-1]?"Takahashi":"Aoki");
}
```

---

### 题解 2：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：西江月·定风波（UID 482610）
- 发布时间：2024-05-19 20:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/tf52p05x

$N$ 不大，状压 dp。

用 $f_{S}$ 表示当状态为 $S$ 时，是否先手必胜。

于是做法就很简单了。

时间复杂度 $O(2^N \times N^2)$。极限是 $8 \times 10^7$，再加点小优化可以更加飞快。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, a[21], b[21], f[2000005];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++)
		cin >> a[i] >> b[i];
	for (int S = 0; S <= ((1 << n) - 1); S++)//状压dp
		for (int i = 1; i <= n; i++)
			for (int j = i + 1; j <= n; j++)
				if (!(S & (1 << i - 1)))
					if (!(S & (1 << j - 1)))//两张牌都没选才能 dp
						if (a[i] == a[j] || b[i] == b[j])
							if (!f[S])
								f[S | (1 << i - 1) | (1 << j - 1)]++;
	if (!f[(1 << n) - 1])//判断是否先手必胜
		cout << "Aoki";
	else
		cout << "Takahashi";
}
```

---

### 题解 3：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：FReQuenter（UID 527598）
- 发布时间：2024-05-19 09:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/co6mij13

注意到 $n\le 18$，于是我们可以直接计算桌面上牌的所有状态是否是先手必胜。

考虑状压。$f_i$ 表示当前二进制下 $i$ 的第 $j$ 位为 $1$，则第 $j$ 张牌仍在桌面上。我们可以预处理每个状态是否是先手必败（没有任何牌可以取走）。转移时只需要看当前状态若能转移到先手必败，那么先手只要选择那样的转移就可以胜利，则当前状态为先手必胜；否则必败。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[18],b[18],f[1<<18];
signed main(){
	cin>>n;
	for(int i=0;i<n;i++) cin>>a[i]>>b[i];
	memset(f,-1,sizeof(f));
	for(int i=0;i<(1<<n);i++){
		bool fl=0;
		for(int j=0;j<n;j++) for(int k=j+1;k<n;k++) if(a[j]==a[k]||b[j]==b[k]) fl=1;
		if(!fl) f[i]=0;
	}
	for(int i=0;i<(1<<n);i++){
		bool fl=0;
		if(f[i]==0) continue;
		for(int j=0;j<n;j++){
			if(i&(1<<j))
			for(int k=j+1;k<n;k++){
				if(i&(1<<k))
				if((a[j]==a[k]||b[j]==b[k])&&f[i^(1<<j)^(1<<k)]==0) fl=1;
			} 
		}
		f[i]=fl;
	}
	cout<<(f[(1<<n)-1]?"Takahashi":"Aoki");
}
```

---

### 题解 4：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：2huk（UID 748509）
- 发布时间：2024-05-19 08:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v4km0z84

> - Takahashi 和 Aoki 在玩公平组合游戏，Alice 先手。有 $n$ 张牌在桌面上，正面写 $a_i$ 反面写 $b_i$。每次玩家可以选择两张正面相同或反面相同的牌并拿走。输出最后的赢家。
> - $1 \le n \le 18$，$1 \le a_i, b_i \le 10^9$。

观察数据范围显然状压 DP。或者说记忆化的暴搜。

设 $f(S)$ 表示「当前每张牌是否存在」的状态为 $S$ 时，当前操作者是否存在必胜策略。显然答案为 $f(0)$。

转移则枚举选择哪两张牌取走。根据定理[${}^{[1]}$](https://oi-wiki.org/math/game-theory/impartial-game/#%E5%8D%9A%E5%BC%88%E5%9B%BE%E5%92%8C%E7%8A%B6%E6%80%81)：

- 没有后继状态的状态是必败状态。
- 一个状态是必胜状态当且仅当存在至少一个必败状态为它的后继状态。
- 一个状态是必败状态当且仅当它的所有后继状态均为必胜状态。

基本上做完了。实现可以用暴搜加记忆化的形式。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 1e6 + 10;

int n;
int a[N][2];
bool st[N];
int f[N];

bool dfs() {
	int t = 0;
	for (int i = 1; i <= n; ++ i ) t = (t << 1 | st[i]);
	if (~f[t]) return f[t];
	
	vector<int> lst;
	for (int i = 1; i <= n; ++ i )
		if (!st[i]) lst.push_back(i);
	
	for (int i = 0; i < lst.size(); ++ i )
		for (int j = i + 1; j < lst.size(); ++ j )
			if (a[lst[i]][0] == a[lst[j]][0] || a[lst[i]][1] == a[lst[j]][1]) {
				st[lst[i]] = st[lst[j]] = true;
				if (!dfs()) return st[lst[i]] = st[lst[j]] = false, f[t] = true;
				st[lst[i]] = st[lst[j]] = false;
			}
	
	return f[t] = false;
}

signed main() {
	cin >> n;
	for (int i = 1; i <= n; ++ i ) {
		cin >> a[i][0] >> a[i][1];
	}
	memset(f, -1, sizeof f);
	puts(dfs() ? "Takahashi" : "Aoki");
	return 0;
}
```

---

### 题解 5：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2024-05-19 07:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j08jv0a2

# 4. [Remove Pairs](https://atcoder.jp/contests/abc354/tasks/abc354_e) - 卡牌配对

## 题意

高桥和青木的面前有 $n$ 张卡牌，每张卡牌的正反面分别写着 $a_i,b_i$ 。编号为 $x,y$ 的卡牌可以被配对并移除，当且仅当满足 $a_x=a_y$ 或 $b_x=b_y$ 。无法再次移除卡牌的人输。高桥先手。判断拥有必胜策略的是高桥还是青木。

## 思路

比 D 简单。

题目中的数据范围为 $1\le n\le 18$，故解法为状压+博弈论。

使用一个整数中的 $n$ 个比特位表示一种游戏状态，即有哪些牌可用。

显然，根据可用的牌，可以枚举出所有该状态的下一步状态。

在一个状态下先手拥有必胜策略，当且仅当该状态至少存在一个后继状态先手必败。

于是暴力枚举的实现是容易的。不过需要一些记忆化，否则有超时的风险。

### 代码

```c++
#include <iostream>
using namespace std;
const int N = 20;
int n, a[N], b[N];
bool bt[1 << N], vis[1 << N];
bool dfs(int mem)
{
    if (vis[mem])
        return bt[mem];
    vis[mem] = true;
    for (int i = 0; i < n; i++)
    {
        if (mem & (1 << i))
            continue;
        for (int j = i + 1; j < n; j++)
        {
            if (mem & (1 << j) or (a[i] != a[j] and b[i] != b[j]))
                continue;
            bt[mem] |= !dfs(mem | (1 << i) | (1 << j));
            if (bt[mem])
                return true;
        }
    }
    return false;
}
int main()
{
    scanf("%d", &n);
    for (int i = 0; i < n; i++)
    {
        scanf("%d%d", a + i, b + i);
    }
    puts(dfs(0) ? "Takahashi" : "Aoki");
}
```

---

### 题解 6：AT_abc354_e 题解

- 作者：Vitamin_B（UID 743373）
- 发布时间：2024-05-19 20:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rddi90za

# 思路
首先考虑朴素 dfs。若 A 必胜，则说明至少有一种情况能使得 B 必败；若 A 必败，则说明无论他取什么（或者不取），B 都必胜。

当然，那样会 TLE：例如当 A 取了 $a,b$ 后 B 取了 $c,d$ 与 A 取了 $c,d$ 后 B 取 $a,b$ 会归为同一种情况，所以我们需要记忆化。记忆化就需要把 $vis$ 数组给当做下标，而 $18$ 维的 $mp$ 数组显然太麻烦，所以我们可以考虑把 $vis$ 数组状态压缩为一个 int 变量，然后就可以记忆化啦。
# 代码
```cpp
# include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair <int, int> pii;
int n, a[20], b[20], vis[262250];
bool dfs (int x) {
	if (~ vis[x])
		return vis[x];
	for (int i = 0; i < n; ++ i)
		if (! (x & 1 << i))
			for (int j = 0; j < n; ++ j)
				if (! (x & 1 << j) && i != j && (a[i] == a[j] || b[i] == b[j]))
					if (! dfs (x | (1 << i) | (1 << j)))
						return (vis[x] = 1);
	return (vis[x] = 0);
}
int main () {
	ios::sync_with_stdio (0);
	cin.tie (0);
	cout.tie (0);
	cin >> n;
	for (int i = 0; i < n; ++ i)
		cin >> a[i] >> b[i];
	memset (vis, -1, sizeof vis);
	cout << (dfs (0) ? "Takahashi" : "Aoki");
	return 0;
}
```

---

### 题解 7：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：Qing_Niao（UID 378467）
- 发布时间：2024-05-19 15:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6xgmyz7u

设 $f_i$ 表示先手剩下 $i$ 集合的纸牌是否能够获胜（$1/0$）。那么显然对于每一个 $i$ 可以到达的状态 $j$，若存在至少一个 $f_j=0$，则必然有 $f_i=1$。否则 $f_i=0$。

直接记忆化一下即可。时间复杂度为 $O(2^n\times n^2)$。

```cpp
int a[N], b[N], n;
int mp[1 << 22];
// 当前选手获胜：1；失败：0
int dfs(int mask) {
    if (!mask) {
        return 0;
    }
    if (mp[mask] != -1) {
        return mp[mask];
    }
    vector<int> v;
    F(i, 0, n - 1) {
        if (mask >> i & 1) {
            v.pb(i);
        }
    }
    F(i, 0, (int)v.size() - 1) {
        F(j, i + 1, (int)v.size() - 1) {
            if (a[v[i]] == a[v[j]] || b[v[i]] == b[v[j]]) {
                int nm = mask ^ (1ll << v[i]) ^ (1ll << v[j]);
                if (!dfs(nm)) {
                    return mp[mask] = 1;
                }
            }
        }
    }
    return mp[mask] = 0;
}
void $() {
    cin >> n;
    memset(mp, -1, sizeof mp);
    F(i, 0, n - 1) {
        cin >> a[i] >> b[i];
    }
    int f = dfs((1ll << n) - 1);
    cout << (f ? "Takahashi" : "Aoki") << '\n';
}

signed main() { $(); }
```

---

### 题解 8：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：_recollector_（UID 795344）
- 发布时间：2024-05-19 14:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ne7ctvny

## 思路
- 用一个数组 $dp_S$ 代表状态 $S$ 时先手是否会赢，$0$ 代表没有删， $1$ 代表删了 。
- 若不能动了或者都是必败，则先手必败，否则先手必胜。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;

int n;
int a[N],b[N];
bool dp[1<<19];//状态S当前操作者是否赢 
bool dfs(int p,int S)//现在是谁操作，状态S，操作者是否赢
{
	if(dp[S])
		return dp[S];
	for(int i=0;i<n;++i)if(!(S&(1<<i)))
		for(int j=i+1;j<n;++j)if(!(S&(1<<j))&&(a[i]==a[j]||b[i]==b[j]))
			{
				int T=S|(1<<i)|(1<<j);
				dp[S]|=dfs(p^1,T)^1;
			}
	return dp[S];
} 
signed main()
{
	cin>>n;
	for(int i=0;i<n;++i)
		cin>>a[i]>>b[i];
	if(dfs(0,0))
		cout<<"Takahashi";
	else
		cout<<"Aoki";
}
```

---

### 题解 9：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：RainRecall（UID 761125）
- 发布时间：2024-05-19 13:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o8enikq5

这个 $n\le 18$，一眼状压。

考虑把 $1$ 当作有这张牌，$0$ 当作没有，比如 $1001$ 就是表示有第 $1$ 张牌和第 $4$ 张牌时的情况。

接下来，设 $dp_i$ 表示牌状态是 $i$ 的时候先手是否必胜（必胜为 $1$，必败为 $0$）。那么首先，$dp_0=0$（没有牌的时候先手必败），接下来因为两个人都十分聪明，所以只要能转移到的状态里面有必败状态，他们就一定会这样走，因为这样他们自己的状态就是必胜状态了。

转移完了之后判断 $dp_{2^n-1}$ 是否为 $1$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,dp[1000005],a[105],b[105];
int main(){
	cin>>n;
	for(int i=0;i<n;++i)cin>>a[i]>>b[i];
	dp[0]=0;
	for(int i=1;i<(1<<n);++i){
		int f=0;
		for(int j=0;j<n;++j){
			for(int k=j+1;k<n;++k){
				if(((1<<j)&i)&&((1<<k)&i)){
					if((a[j]==a[k]||b[j]==b[k])&&dp[i^(1<<j)^(1<<k)]==0)f=1;
				}
			}
		}
		dp[i]=f;
	}
	cout<<(dp[(1<<n)-1]?"Takahashi":"Aoki");
	return 0;
}

```

---

### 题解 10：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：stripe_python（UID 928879）
- 发布时间：2024-05-19 10:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qnwv6f0z

建议标签：dp、状态压缩。建议难度：黄。

比较套路的一个状态压缩 DP。用 $s$ 的第 $i$ 位表示第 $i$ 张牌选了没有，$dp_s$ 表示当前情况的操作者是否能胜利。

先手的胜利条件就是能否转移到后手的必败状态。

边界：只剩 $0$ 或 $1$ 张牌时，先手必败。

本蒟蒻赛时打了记忆化搜索。复杂度 $O(n^2 2^n)$，可以 bitset 优化。

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, a[20], b[20];

int dp[1 << 19];

int dfs(int s) {
	if (dp[s] < 0x3f3f3f3f) return dp[s];
	int cnt = __builtin_popcount(s);
	if (cnt >= n - 1) return dp[s] = 0;
	for (int i = 1; i <= n; i++) {
		if (s >> (i - 1) & 1) continue;
		for (int j = i + 1; j <= n; j++) {
			if (s >> (j - 1) & 1) continue;
			if (a[i] != a[j] && b[i] != b[j]) continue;
			int t = s | (1 << (i - 1));
			t = t | (1 << (j - 1));
			if (!dfs(t)) return dp[s] = 1;
		}
	}
	return dp[s] = 0;
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> a[i] >> b[i];
	memset(dp, 0x3f, sizeof(dp));
	cout << (dfs(0) ? "Takahashi" : "Aoki");
	return 0;
}
```

---

### 题解 11：AT_abc354_e 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2024-05-19 08:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/15ia4s5f

看到题目发现是博弈论，数据范围很小，所以首先考虑爆搜。

根据博弈论基本思路，如果一个节点的所有儿子都是胜，那么说明走到这一步的人必输。反之，儿子中若有一个为负，那么这个节点必胜。最后只需要看根节点的胜负就行了。使用一个 $v_i$ 记录这张牌是否被取走，然后发现 TLE 了。

这是因为我们可能会出现重复搜索的情况，假设所有牌正反都相同的情况。

所以我们可以启动记忆化搜索。发现 $v$ 只有 $01$ 两种取值，所以可以状态压缩，使用一个二进制数来记录。

```cpp
#include<bits/stdc++.h>
#pragma GCC optimize("O3")
using namespace std;
int n,a[20],b[20],v[20],f[1000005];
bool dfs(int op,int now)//op表示谁在取牌，now表示当前牌的情况
{
  if(f[op][now]!=-1) return f[op][now];//出现重复搜索的情况
  int res=0;
  for(int i=0;i<n;i++)
  {
    if(now&(1<<i)) continue;//这张牌被取过了
    for(int j=i+1;j<=n;j++)
    {
      if(now&(1<<j)) continue;
      if(a[i]==a[j]||b[i]==b[j]) res|=!dfs(!op,now|(1<<i)|(1<<j));//符合要求，尝试取走
    }
  }
  return f[op][now]=res;
}
int main()
{
	ios::sync_with_stdio(0);
  memset(f,-1,sizeof(f));
  cin>>n;
  for(int i=1;i<=n;i++) cin>>a[i]>>b[i];
	if(dfs(0,0)) cout<<"Takahashi";
  else cout<<"Aoki";
  return 0;
}
```

---

### 题解 12：题解：AT_abc354_e [ABC354E] Remove Pairs

- 作者：RainPPR（UID 371511）
- 发布时间：2024-05-19 19:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fi1ua6lu

注意到 $N\le18$，这是我们最~~不~~喜欢的数据范围：状态压缩。

直接开始猜状态设计，设，

$$
F(e,0/1)
$$

表示现在仅剩 $e$ 集合中的牌，先手、后手是否可以获胜。

容易发现，我们取走一张牌后：

如果下一步的人必败，则这一步的人必胜，因为可以走这个状态。

反之，这个人必败。

过于板子的状压 DP 了，具体的转移见下面代码。

复杂度为 $\mathcal O(2^nn^2)$，其中 $2^n$ 为集合数量，$n^2$ 为转移复杂度。

因为状压不好写，于是进行记忆化搜索，这道题没有卡掉，因此可用。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define endl '\n'

struct emm { int a, b; };

int n; vector<emm> a;

int mem[2][(1 << 18) + 5];

int solev(int e, int op) {
    if (mem[op][e] != -1) return mem[op][e];
    for (int i = 0; i < n; ++i) {
        if (!(e & (1 << i))) continue;
        for (int j = i + 1; j < n; ++j) {
            if (!(e & (1 << j))) continue;
            if (a[i].a != a[j].a && a[i].b != a[j].b) continue;
            if (solev(e - (1 << i) - (1 << j), op ^ 1) == 0) return mem[op][e] = 1;
        }
    }
    return mem[op][e] = 0;
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    cin >> n; a.resize(n); memset(mem, -1, sizeof mem);
    for (int i = 0; i < n; ++i) cin >> a[i].a >> a[i].b;
    cout << (solev((1 << n) - 1, 0) ? "Takahashi" : "Aoki") << endl;
    return 0;
}
```

---

### 题解 13：AT_abc354_e [ABC354E] Remove Pairs

- 作者：nightwatch.ryan（UID 961351）
- 发布时间：2024-05-19 19:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5rmnt2yb

### 思路
注意到 $1 \leq n \leq 18$，我们可以用记忆化搜索来解决本题。

我先对搜索函数做一些解释：
- 这个函数的意思是当前状态下谁有必胜策略。
- 返回 `true` 代表 `Takahashi` 有必胜策略。
- 返回 `false` 代表 `Aoki` 有必胜策略。

接下来我们讲解实现步骤：
- 循环枚举 $1 \sim n$ 的每张卡片，设当前枚举到的卡片为 $i$。
- 判断当前状态下第 $i$ 张卡片有没有拿过
- 如果没有拿过，那么循环枚举第 $i+1 \sim n$ 的每张卡片，这里枚举到的卡片我们设为 $j$。
- 判断当前状态下第 $j$ 张卡片有没有拿过。
- 如果没有拿过，并且第 $i$ 张卡片的正面与 $j$ 张卡片的正面相同，或者第 $i$ 张卡片的反面与 $j$ 张卡片的反面相同。那么我们就将当前状态设为 $i$ 和 $j$ 已经拿过了，然后搜索这个状态，并且记录答案。

我的代码中使用了位掩码技术，感兴趣的读者可以自行百度了解。
### 代码
[完整代码点这里](https://www.luogu.com/paste/c9rnsqw7)

---

