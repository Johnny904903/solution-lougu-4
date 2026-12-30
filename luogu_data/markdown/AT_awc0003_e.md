# AT_awc0003_e 荷物の配送トラック

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_awc0003_e

## 题目描述

高桥在一家运输公司工作。今天，他需要将 $N$ 个包裹从分发中心运送到目的地。每个包裹编号为 $1$ 到 $N$，包裹 $i$ 的重量为 $W_i$ 千克。

分发中心有 $M$ 辆卡车，每辆卡车编号为 $1$ 到 $M$。卡车 $j$ 的最大载重为 $C_j$ 千克，即装载到该卡车上的包裹总重量不能超过 $C_j$ 千克。每辆卡车可以装任意数量的包裹，也可以不装任何包裹。

每个包裹必须完整地装载到一辆卡车上，且每个包裹只能被装上一辆卡车。请判断是否有可能在不超过任何卡车最大载重的前提下，将全部 $N$ 个包裹分配到卡车上。

## 输入格式

> $N$ $M$  
> $W_1\ W_2\ \ldots\ W_N$  
> $C_1\ C_2\ \ldots\ C_M$

- 第一行包含两个整数 $N$ 和 $M$，用空格分隔，分别表示包裹数和卡车数。
- 第二行包含 $W_1, W_2, \ldots, W_N$，用空格分隔，依次表示每个包裹的重量。
- 第三行包含 $C_1, C_2, \ldots, C_M$，用空格分隔，依次表示每辆卡车的最大载重。

## 输出格式

如果可以将所有包裹分配到卡车上，使得每辆卡车的载重不被超过，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
3 2
3 5 2
6 4
```

### 样例输出 #1

```text
No
```

### 样例输入 #2

```text
4 2
10 20 30 40
50 50
```

### 样例输出 #2

```text
Yes
```

### 样例输入 #3

```text
8 3
15 25 30 10 20 35 5 40
80 60 50
```

### 样例输出 #3

```text
Yes
```

## 提示

### 数据范围

- $1 \leq N \leq 15$
- $1 \leq M \leq 15$
- $1 \leq W_i \leq 10^8\ (1 \leq i \leq N)$
- $1 \leq C_j \leq 10^9\ (1 \leq j \leq M)$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_awc0003_e 荷物の配送トラック

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-02-15 13:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/z90550k4

状压 DP。

设 $dp_{i, j}$ 为前 $i$ 辆卡车是否（$1$ 或 $0$）能装下集合 $j$ 的物品。

::::info[如何转移]{open}
在枚举 $i,j$ 后，枚举 $j$ 的子集 $k$，若 $j$ 与 $k$ 的差集（相当于补集，`j ^ k`）的重量（可预处理） $\le$ 此卡车的载重量，即可转移：`dp[i][j] |= dp[i - 1][k]`。
::::

::::info[Code]
```cpp
#include <iostream>
using namespace std;

int n, m, w[20], c[20], cnt[35000];
bool dp[20][35000];

int main() {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (register int i = 1; i <= n; cin >> w[i], ++i);
    for (register int i = 1; i <= m; cin >> c[i], ++i);
    for (register int i = 0; i < (1 << n); ++i) for (register int j = 0; (1 << j) <= i; ++j) if ((i & (1 << j)) == (1 << j)) cnt[i] += w[j + 1];//预处理每个集合的重量
    dp[0][0] = true;

    for (register int i = 1; i <= m; ++i) for (register int j = 0; j < (1 << n); ++j) for (register int k = j; ; k = ((k - 1) & j))/*枚举子集*/ {
        int tmp = j ^ k;//差集
        if (cnt[tmp] <= c[i]) dp[i][j] |= dp[i - 1][k];
        if (!k/*最后的子集*/ || dp[i][j]/*已经可以装下*/) break;
    }

    if (dp[m][(1 << n) - 1]) cout << "Yes";
    else cout << "No";
    return 0;
}
```
::::

---

### 题解 2：awc0003e

- 作者：Fall_Dream（UID 1373205）
- 发布时间：2026-02-11 19:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jftk6619

看到 $N,M\le 15$ 显然为状压 dp。由于我想不到 $O(n2^n)$ 的牛逼解法，所以这里讲一个好想的 $O(n3^n)$ 做法。

把状态 $S$ 设为是否装第 $i$ 个包裹，比如 $(01)_2$ 状态就是不装第 $1$ 个包裹装第二个包裹。\
设 $dp_{i,S}$ 为能否只用前 $i$ 个火车装得下状态 $S$，$\text{sum}_S$ 为状态 $S$ 的重量和。\
显然有转移方程 $\displaystyle dp_{i,S}=\bigvee_{\substack{T\subset S\\ \text{sum}_{S\setminus T} \le C_i}} dp_{i-1,T}$。

说人话就是对于所有 $S$ 的所有满足 $\text{sum}_{S\setminus T}\le C_i$ 的子集 $T$，取 $dp_{i-1,T}$ 的逻辑或和，原理就是枚举这辆车装哪些包裹。

然后实现就比较容易了，[贴个代码（滚动数组实现）](https://atcoder.jp/contests/awc0003/submissions/73217324)。

---

### 题解 3：题解：AT_awc0003_e 荷物の配送トラック

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-13 08:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k2yvp2lu

## Solution

直接贪心不太可做，发现 $n$ 很小考虑状压 dp。

设 $f_{i,s}$ 表示考虑前 $i$ 辆卡车，当前装了二进制集合 $s$ 中的货物是否可行。

转移时枚举 $s$ 子集 $t$，如果第 $i$ 辆卡车可以装下 $s\oplus t$ 集合里的东西，就可以转移 $f_{i,s}\leftarrow f_{i-1,t}$。

枚举 $s$ 和子集枚举按照代码中的方法是 $O(3^n)$ 的，预处理“某一辆卡车能否装下某一集合中的物品”即可做到 $O(m3^n)$。

## Code

```cpp
const int N = 20;
int n, m, a[N], b[N], f[N][(1<<15)+5], c[N][(1<<15)+5];
bool can(int p, int s) {
	int cur = 0;
	F(i, 1, n) if (s >> (i-1) & 1) cur += a[i];
	return (cur <= b[p]);
}
void mian() {
	cin >> n >> m;
	F(i, 1, n) cin >> a[i];
	F(i, 1, m) cin >> b[i];
	int full = (1<<n)-1;
	f[0][0] = 1;
	F(j, 1, m) F(i, 0, full) c[j][i] = can(j,i);
	F(i, 1, m) {
		F(s, 0, full) {
			for (int t = s; t; t = (t - 1) & s) if (c[i][s^t]) f[i][s] |= f[i-1][t];
			if (c[i][s]) f[i][s] |= f[i-1][0];
		}
	}
	cout << (f[m][full] ? "Yes\n" : "No\n");
}
signed main() {
	int T = 1; 
	F(_, 1, T) mian();
//	TM
	return 0;
}
```

---

### 题解 4：题解：AT_awc0003_e

- 作者：ChenHaoQi（UID 1421527）
- 发布时间：2026-02-12 12:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ntesz9ky

### 题意
有 $N$ 个包裹，$M$ 辆卡车。第 $i$ 个包裹的重量为 $W_i$，第 $j$ 辆卡车的载重量为 $C_i$。每个包裹不能拆分，必须完全装载到一辆卡车上。问能否用这 $M$ 辆卡车装载完这 $N$ 个包裹。

数据范围：$1 \le N,M \le 15,1 \le W_i \le 10^8,1\le C_i \le 10^9$。

### 解法
这里提供两种不同形式的解法，思路上其实大同小异：
::::info[状态压缩 DP]
由于 $N,M$ 最大仅有 $15$，我们考虑指数复杂度的算法。

首先，我们用二进制数 $mask$ 表示一个包裹的集合，其中 $mask$ 的第 $i$ 位表示第 $i$ 个包裹的选与不选。

定义 $f_{i,mask}$ 表示仅用前 $i$ 辆卡车能否装下 $mask$ 所表示的包裹集合，则最终答案为 $f_{M,2^N-1}$。

转移方法：对于当前的第 $i$ 辆卡车，枚举所有可能的 $mask$。如果前 $i-1$ 辆卡车可以将 $mask$ 装下（$f_{i-1,mask}= \operatorname{true}$），则向后转移：枚举 $mask$ 的补集的所有子集 $sub$，若 $sub$ 可以被第 $i$ 辆卡车装下，则使 $f_{i,mask|sub}=\operatorname{true}$，即 $mask$ 与 $sub$ 的并集 $mask|sub$ 可以被前 $i$ 辆装下。

判断集合 $sub$ 能否被第 $i$ 辆车装下时需要 $O(N)$ 的时间复杂度，所以我们可以提前预处理出所有集合的包裹重量和，将这一步优化到 $O(1)$。

那么此时的时间复杂度则为 $O(M \times\sum_{mask=0}^{2^N-1} 2^{N-\operatorname{popcount}(mask)}-1 )=O(M \times[\sum_{k=0}^N (C_N^k\times2^{N-k})-2^N])=O(M\times [(1+2)^N-2^N])=O(M\times 3^N)$，最大来到 $15\times 3^{15}=215233605=2.15\times10^{8}$，常数较小可以通过，实际上也通过了。空间复杂度则为 $O(M \times 2^N)$。

:::align{center}
[AC 记录：$206$ ms $2444$ KB](https://atcoder.jp/contests/awc0003/submissions/73230762)
:::
```cpp line-numbers
#include<iostream>
#include<cstring>
using namespace std;

#define AWC0003_E 0
const int maxn=15,maxmask=(1<<15);
long long w[maxn+5],c[maxn+5];
long long s[maxmask+5];
bool f[maxn+5][maxmask+1];
int n,m;

int main(){
	cin>>n>>m;
	for(int i=1; i<=n; i++){
		cin>>w[i];
	}
	for(int i=1; i<=m; i++){
		cin>>c[i];
	}
	for(int mask=0; mask<(1<<n); mask++){
		long long sum=0;
		for(int i=0; i<n; i++){
			if(mask>>i&1) sum+=w[i+1];
		}
		s[mask]=sum;
	}
	f[0][0]=true;
	for(int i=1; i<=m; i++){
		for(int mask=0; mask<(1<<n); mask++){
			if(!f[i-1][mask]) continue;
			int rest=((1<<n)-1)^mask;
			for(int sub=rest; sub>=0; sub=(sub-1)&rest){ // 枚举 rest 的所有子集，包括空集
				if(s[sub]<=c[i]) f[i][mask|sub]=true;
				if(!sub) break; //手动退出，否则 -1&rest=rest，死循环
			}
		}
	}
	if(f[m][(1<<n)-1]) cout<<"Yes";
	else cout<<"No";
	
	return AWC0003_E;
}
```

此时我们发现，$f_{i,mask}$ 的值只与 $f_{i-1}$ 一行的值相关，所以我们可以进行压维。注意压维后需要倒序遍历 $mask$，避免本轮更新的状态覆盖了上一轮导致本轮的更新出错，和背包 DP 的原理是一样的。这样空间复杂度就被优化到了 $O(2^N)$。

:::align{center}
[AC 记录：$205$ ms $1932 $ KB](https://atcoder.jp/contests/awc0003/submissions/73230727)
:::

```cpp line-numbers
#include<iostream>
using namespace std;

#define AWC0003_E 0
const int maxn=15,maxmask=(1<<15);
long long w[maxn+5],c[maxn+5];
long long s[maxmask+5];
bool f[maxmask+1];
int n,m;

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1; i<=n; i++){
		cin>>w[i];
	}
	for(int i=1; i<=m; i++){
		cin>>c[i];
	}
	for(int mask=0; mask<(1<<n); mask++){
		long long sum=0;
		for(int i=0; i<n; i++){
			if(mask>>i&1) sum+=w[i+1];
		}
		s[mask]=sum;
	}
	f[0]=true;
	for(int i=1; i<=m; i++){
		for(int mask=(1<<n)-1; mask>=0; mask--){ //倒序！！
			if(!f[mask]) continue;
			int rest=((1<<n)-1)^mask;
			for(int sub=rest; sub; sub=(sub-1)&rest){
				if(s[sub]<=c[i]) f[mask|sub]=true;
			}
		}
	}
	if(f[(1<<n)-1]) cout<<"Yes";
	else cout<<"No";
	
	return AWC0003_E;
}
```

虽然这种做法可以通过本题，但实际上还有复杂度更优的做法。可以发现，在前面的算法中，对于每一辆车，我们都重复地枚举了相同的 $(mask,sub)$ 集合。然而实际上我们关心的只是能装载 $mask|sub$ 的车数，并非具体的车辆编号，于是我们可以做出如下改进：

+ 定义状态 $f_{mask}$ 表示装载 $mask$ 所表示的包裹集合的最小车辆数。
+ 将卡车容量从大到小排序。
+ 直接枚举 $mask$ 及其补集的所有子集 $sub$，若 $sub$ 可以被第 $f_{mask}+1$ 辆车装下，更新 $f_{mask|sub}=\max(f_{mask|sub},f_{mask}+1)$。

为何要这般改进呢？我们注意到，任何 $k$ 辆车可以装载的 $mask$ 集合都可以由容量最大的 $k$ 辆车装载。于是，我们不妨令任何满足 $f_{mask}=k$ 的 $mask$ 都是由容量最大的 $k$ 辆车装载，那么接下来的容量第 $k+1$ 辆车只要能装下 $sub$，就说明 $mask|sub$ 所表示的集合能被 $k+1$ 辆卡车装下，所以更新状态 $f_{mask|sub}=\max(f_{mask|sub},f_{mask}+1)$。只要进行排序，容量第 $k$ 大的车直接就是第 $k$ 辆，方便转移的操作，毕竟 $O(N\log N)$ 在 $O(3^N)$ 面前就是九牛一毛。

这样我们不需要再枚举车辆，去除了 $O(M)$ 的时间复杂度，将整个算法的时间复杂度降至了 $O(3^N)$。

:::align{center}
[AC 记录：$21$ ms $2092 $ KB](https://atcoder.jp/contests/awc0003/submissions/73250345)
:::

```cpp line-numbers
#include<iostream>
#include<algorithm>
#include<cstring>
using namespace std;

#define AWC0003_E 0
const int maxn=15,maxmask=(1<<15);
long long w[maxn+5],c[maxn+5];
long long s[maxmask+5];
long long f[maxmask+1];
int n,m;

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1; i<=n; i++){
		cin>>w[i];
	}
	for(int i=1; i<=m; i++){
		cin>>c[i];
	}
	for(int mask=0; mask<(1<<n); mask++){
		long long sum=0;
		for(int i=0; i<n; i++){
			if(mask>>i&1) sum+=w[i+1];
		}
		s[mask]=sum;
	}
	sort(c+1,c+1+m,greater<long long>()); //倒序排序 
	memset(f,0x3f,sizeof(f));
	f[0]=0;
	for(int mask=0; mask<(1<<n); mask++){
		if(f[mask]>m) continue;
		int rest=((1<<n)-1)^mask; 
		for(int sub=rest; sub; sub=(sub-1)&rest){
			if(s[sub]<=c[f[mask]+1]) f[mask|sub]=min(f[mask|sub],f[mask]+1);
		}
	}
	if(f[(1<<n)-1]<=m) cout<<"Yes";
	else cout<<"No";
	
	return AWC0003_E;
}
```
::::

::::info[DFS + 记忆化搜索]
同样地，用二进制数 $mask$ 表示一个包裹的集合，其中 $mask$ 的第 $i$ 位表示第 $i$ 个包裹的选与不选。

这种做法实际上延续了第一种状压 DP 的思路。我们同样对每一种可能的 $mask$ 进行重量求和，方便后续计算。我们定义一个递归函数 `bool dfs(mask,i)`，表示从 $i$ 开始往后的 $N-i$ 辆车能否装载 $mask$ 所表示的包裹集合。从 $(2^N-1,0)$开始递归搜索：

+ $mask=0$，说明成功将包裹装完了，直接返回 $\operatorname{true}$。
+ $i>m，mask\neq0$，说明这个方案 $m$ 辆车无法装载完所有包裹，返回 $\operatorname{false}$。
+ 不选当前的第 $i$ 辆卡车，往 `dfs(mask,i+1)` 递归
+ 选当前的第 $i$ 辆卡车，枚举 $mask$ 的所有子集 $sub$，若 $sub$ 能被第 $i$ 辆卡车装下，往 `dfs(mask^sub,i+1)` 递归。

递归过程中，只要上述往下递归的函数返回 $\operatorname{true}$，当前函数就返回 $\operatorname{true}$，保证 $\operatorname{true}$ 能不断往上传递。若至函数结束都没有接收到 $\operatorname{true}$，便返回 $\operatorname{false}$，表示从 $i$ 开始往后的 $N-i$ 辆车无法装载 $mask$ 所表示的包裹集合。这样我们最后只要关心 `dfs((1<<n)-1,0)` 的返回值即可。

为了避免重复搜索，可以进行记忆化，将 `dfs(mask,i)` 的返回值记录于数组 $vis_{mask,i}$ 中，下次遇到即可直接返回。

在这个搜索算法中，状态总数为 $2^N\times (M+1)$，由于我们采用了记忆化搜索，空间复杂度约为 $O(M\times 2^N)$。所有状态枚举子集的总次数为 $\sum_{i=0}^{M}\sum_{mask=0}^{2^N-1}(2^{\operatorname{popcount}(mask)}-1)$，时间复杂度约为 $O((M+1)\times\sum_{k=0}^{N}(C_{N}^k\times2^k))\approx O(M\times 3^N)$。
:::align{center}
[AC 记录：$170 $ ms](https://atcoder.jp/contests/awc0003/submissions/73218568)[ $4492 $ KB](https://atcoder.jp/contests/awc0003/submissions/73250816)
:::
```cpp line-numbers
#include<iostream>
#include<cstring>
using namespace std;

#define AWC0003_E 0
const int maxn=15,maxmask=(1<<15);
long long w[maxn+5],c[maxn+5];
long long s[maxmask+5];
int vis[maxmask+5][maxn+5];
int n,m;

bool dfs(int mask,int i){
	if(mask==0) return true;
	if(i==m+1) return false;
	if(~vis[mask][i]) return vis[mask][i];
	if(dfs(mask,i+1)) return vis[mask][i]=1;
	for(int sub=mask; sub>0; sub=(sub-1)&mask){ // 枚举 mask 的所有子集
		if(s[sub]<=c[i]){
			if(dfs(mask^sub,i+1)) return vis[mask][i]=1;
		}
	}
	return vis[mask][i]=0;
}

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1; i<=n; i++){
		cin>>w[i];
	}
	for(int i=1; i<=m; i++){
		cin>>c[i];
	}
	for(int mask=0; mask<(1<<n); mask++){
		long long sum=0;
		for(int i=0; i<n; i++){
			if(mask>>i&1) sum+=w[i+1];
		}
		s[mask]=sum;
	}
	
	memset(vis,-1,sizeof(vis));
	if(dfs((1<<n)-1,1)) cout<<"Yes";
	else cout<<"No";
	return AWC0003_E;
}
```
::::

---

### 题解 5：题解：AT_awc0003_e 荷物の配送トラック

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-02-13 08:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wyl41cg9

状压 dp。

我们设 $f_{i,j}$ 为考虑前 $i$ 辆卡车，成功运输的包裹构成的集合为 $j$ 是否可能。

每次转移的时候枚举 $j$ 的子集 $k$，设它们的差集为 $S$，有转移：
$$
f_{i,j} \leftarrow f_{i-1,k}
$$
能转移当且仅当 $S$ 中所有包裹的重量和不超过 $C_i$。$S$ 中所有包裹的重量和可以预处理。

时间复杂度 $O(m3^n)$。
::::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
#define void inline void
using namespace std;
const int maxn = 16;
int n, m;
int a[maxn], b[maxn], f[maxn][32770], g[32770];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = 1; i <= m; i++) cin >> b[i];
    f[0][0] = 1;
    for (int i = 0; i < (1ll << n); i++) {
        for (int j = 0; j < n; j++) {
            if ((i >> j) & 1) g[i] += a[j];
        }
    }
    for (int i = 1; i <= m; i++) {
        for (int j = 0; j < (1ll << n); j++) {
            for (int k = j;; k = (k - 1) & j) {
                int S = j ^ k;
                if (g[S] <= b[i]) f[i][j] |= f[i - 1][k];
                if (k == 0 || f[i][j]) break; 
            }
        }
    }
    cout << (f[m][(1ll << n) - 1] ? "Yes" : "No");
    return 0;
}
```

::::

---

### 题解 6：题解：AT_awc0003_e 荷物の配送トラック

- 作者：im_gay（UID 1173109）
- 发布时间：2026-02-14 13:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8s19ewj9

这种问题有点难啊，给出一个 $\mathcal O(m3^n)$ 的做法。

考虑设 $f_{i,S}$ 表示前 $i$ 个卡车装了 $S$ 状态的货物，是否可行。考虑如何转移。

显然，第 $i+1$ 个卡车只需要考虑 $S$ 补集的每个子集即可，从而当 $f_{i,S}=1$ 时，能推出 $f_{i+1,S \cup T} = 1$，其中 $S \cap T = \varnothing$ 且 $T$ 集合的物品重量总和不超过 $i+1$ 卡车的限度。

这个总复杂度是 $\mathcal O(m3^n)$ 的，可以通过。但为什么呢？

考虑内层循环复杂度其实是 $\sum\limits_{S \subseteq [n]} 2^{|S|} = \sum\limits_{i=0}^n \binom{n}{i} 2^i$，这是 $(2+1)^n$ 的二项式定理展开形式，所以复杂度为 $3^n$，详情见代码吧。

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=16;
int n,m,w[N],c[N],sum[1<<N];
bool dp[1<<N][N];

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>w[i];
	for(int i=1;i<=m;i++)cin>>c[i];
	for(int S=0;S<(1<<n);S++){
		int tot=0;
		for(int i=1;i<=n;i++)if((S>>(i-1))&1)
			tot+=w[i];
		sum[S]=tot;
	}
	dp[0][0]=1;
	for(int i=0;i<m;i++)
		for(int S=0;S<(1<<n);S++){
			if(!dp[S][i])continue;
			dp[S][i+1]=1;
			int sub=(~S)&((1<<n)-1),T=sub;
			for(;T;T=sub&(T-1))
				if(sum[T]<=c[i+1])
					dp[S|T][i+1]=1;
		}
	cout<<(dp[(1<<n)-1][m]?"Yes":"No");
}
```

---

