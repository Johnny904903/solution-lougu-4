# AT_abc236_f [ABC236F] Spices

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc236_f

## 题目描述

在香料店里，有 $2^N-1$ 种香料，分别为香料 $1$、香料 $2$、$\ldots$、香料 $2^N-1$，每种香料各有 $1$ 个出售。对于 $i=1,2,\ldots,2^N-1$，香料 $i$ 的价格为 $c_i$ 日元。高桥君可以任意购买这些香料。

高桥君回家后，会从买到的香料中选择至少 $1$ 种，将它们组合做成咖喱。  
如果高桥君组合了香料 $A_1$、香料 $A_2$、$\ldots$、香料 $A_k$ 共 $k$ 种香料，则做出的咖喱的辣度为 $A_1 \oplus A_2 \oplus \cdots \oplus A_k$。这里，$\oplus$ 表示按位异或运算。

高桥君希望回家后能根据心情决定做出的咖喱辣度，因此他想要购买一些香料，使得可以做出辣度为 $1$ 到 $2^N-1$ 的任意整数的咖喱。请输出高桥君可能需要支付的最小金额。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $c_1$ $c_2$ $\ldots$ $c_{2^N-1}$

## 输出格式

请输出高桥君可能需要支付的最小金额。

## 样例

### 样例输入 #1

```text
2
4 5 3
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
4
9 7 9 7 10 4 3 9 4 8 10 5 6 3 8
```

### 样例输出 #2

```text
15
```

## 提示

## 限制条件

- $2 \leq N \leq 16$
- $1 \leq c_i \leq 10^9$
- 输入均为整数

## 样例解释 1

如果高桥君购买香料 $1$ 和香料 $3$，则可以如下方式做出辣度为 $1$ 到 $3$ 的任意整数的咖喱：
- 要做辣度为 $1$ 的咖喱，只需使用香料 $1$；
- 要做辣度为 $2$ 的咖喱，组合香料 $1$ 和香料 $3$；
- 要做辣度为 $3$ 的咖喱，只需使用香料 $3$。

此时高桥君需要支付的金额为 $c_1 + c_3 = 4 + 3 = 7$ 日元，这是可能的最小金额。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：abc 236 f 题解

- 作者：Yan719（UID 658291）
- 发布时间：2023-03-21 14:08
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/ugilzcxq

# abc 236 f

## 题意

有 $2 ^ N - 1$ 个数字，分别编号为 $1, 2, \dots, 2 ^ N - 1$，想获得编号为 $i$ 的数字需要支付 $c_i$ 的代价。

现在你可以从这些数字中选出一些数，使得你可以通过某些数的编号的异或和来表示出 $[1, 2 ^ N - 1]$ 中的所有数。

请你求出最少需要支付多少代价。

## 思路

贪心。

首先，我们可以想到这样一种做法：

1. 因为想要让支付的代价最少，所以将所有的 $c_i$ 从小到大排序。

2. 如果当前的这个 $i$ 已经被标记过了，那么也就说明当前的 $i$ 可以被别的数凑出来，那么就直接跳过。否则，将 $i$ 和其他已经被标记过的元素取一次异或和所得到的值标记，并标记 $i$，累加和。

那么，时间复杂度是多少呢？

总共有 $2 ^ N - 1$ 个元素，每次枚举被标记过的元素最多需要 $2 ^ N - 1$ 次。

总时间复杂度为 $O(2 ^ {2 \times N})$，肯定会超时。

**但是，真的是这样的吗？**

### 时间复杂度分析

我们将排序后的序列 $c$ 对应的编号记作 $p_1, p_2, \dots, p_{2 ^ N - 1}$，当前选的元素的编号集合为 $S$。

当枚举到第 $i$ 个元素时，若当前通过 $S$ 凑出了 $a_1, a_2, \dots a_k$，并且 $p_i$ 不在 $a_1, a_2, \dots, a_k$ 中，那么如果在 $S$ 中加入 $p_i$，可以得到与 $a_1, a_2, \dots, a_k$ 均不同的 $p_i, p_i \oplus a_1, \dots, p_i \oplus a_k$。

假设 $p_i \oplus a_1$ 在 $a_1, a_2, \dots, a_k$ 中，存在 $x_1, x_2, \dots, x_m \in S$，$x_1 \oplus x_2 \oplus \dots \oplus x_m = p_i \oplus a_1$。

则 $x_1 \oplus x_2 \oplus \dots \oplus x_m \oplus a_1 = p_i \in \{a_1, a_2, \dots, a_k\}$，但是 $p_i \notin \{a_1, a_2, \dots, a_k\}$。

所以每一次往 $S$ 中添加一个元素，$S$ 中的元素数量会变成原来的两倍，而 $S$ 中最后只有 $2 ^ N - 1$ 个元素，也就意味着最多加入 $n$ 个元素。

而加入 $N$ 个元素肯定是可以凑出 $[1, 2 ^ N - 1]$ 的，我们可以直接选择 $1, 2, 4, 8, 16 \dots 2 ^ N - 1$。

那么，时间复杂度为 $O(N \times 2 ^ N)$。

### 贪心最优性证明

我们需要证明这样两个事情：

1. 若当前 $p_i$ 可以被凑出，不选 $p_i$。

2. 若当前不能凑出 $p_i$，选择 $p_i$ 是最优的。

------------

先证明第一点：

令最终选出的数所构成的集合为 $S'$，那么 $\forall z \in \{1, 2, \dots, 2 ^ N - 1\}$，都有 $x_1 \oplus x_2 \oplus \dots \oplus x_m = z(x_1, x_2, \dots, x_m \in S')$。

如果 $x_1, x_2, \dots, x_m$ 中有一个数为 $p_i$，我们不妨令这个数为 $x_1$。

那么 $z = p_i \oplus x_2 \oplus \dots \oplus x_m$。

因为 $p_i$ 可以被凑出，所以 $\exists y_1, y_2, \dots, y_k \in S$，且 $p_i = y_1 \oplus y_2 \oplus \dots \oplus y_k$，则 $z = y_1 \oplus \dots \oplus y_k \oplus x_2 \oplus \dots \oplus x_m$。

所以，可以证明，$z$ 不用 $p_i$ 凑出。

------------

接下来证明第二点：

令 $C(S)$ 表示 $\sum \limits _ {i \in S} c_i$。

假设 $p_i$ 不在 $S'$ 时（$p_i \notin S'$），$C(S')$ 是最优的。

则 $\forall x_1, x_2, \dots, x_m \in S'$，且 $p_i = x_1 \oplus x_2 \oplus \dots \oplus x_m$。

由于当前用 $S$ 中的元素凑不出 $p_i$，那么说明，$x_1, x_2, \dots, x_m$ 中至少有一个元素不属于 $S$，不妨假设这个元素为 $x_1$，也就是 $x_1 \notin S$。

$\forall z \in \{1, 2, \dots, 2 ^ N - 1\}$，$\exists y_1, \dots, y_k \in S'$，且 $z = y_1 \oplus y_2 \oplus \dots \oplus y_k$。

如果 $y_1, y_2, \dots, y_k$ 中有一个为 $x_1$，不妨设 $y_1 = x_1$。

也就是说 $z = x_1 \oplus y_2 \oplus \dots \oplus y_k = p_i \oplus x_2 \oplus \dots \oplus x_m \oplus y_2 \oplus \dots \oplus y_k$。

所以如果集合 $S'$ 中去掉 $x_1$ 并加上 $p_i$ 也是合法的。

因为 $x_1 \notin S$，所以 $C_{x_1} \ge C_{p_i}$，则 $C(S')$ 并不一定是最优的。

---

### 题解 2：[题解]AT_abc236_f [ABC236F] Spices

- 作者：WaterSun（UID 383395）
- 发布时间：2023-12-11 18:44
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/e9aqdl0z

# 思路

首先对所有的 $c$ 从小到大排序，然后对于每一个值如果之前能凑出就不选，否则就选。

这样做显然是对的。令 $p_1,p_2,\dots,p_{2^n-1}$ 表示将 $c$ 排序之后，对应原来的下标；$S$ 表示选出数的集合；$S'$ 表示最终选出数的集合。可以证明两个问题：

1. 如果 $p_i$ 可以被已选出数凑出，则不需要选 $p_i$。

2. 如果 $p_i$ 不可以被已选出的数凑出，则选 $p_i$ 最优。

---

对于第一个问题，我们总可以选出 $x_1,x_2,\dots,x_k \in S$，使得 $x_1 \oplus x_2 \oplus \dots \oplus x_k = p_i$。

如果 $p_i \in S'$，并且能选出 $p_i,y_1,y_2,\dots,y_q \in S'$，使得 $z = p_i \oplus y_1 \oplus y_2 \oplus \dots \oplus y_q$，那么一定有 $z = x_1 \oplus x_2 \oplus \dots \oplus x_k \oplus y_1 \oplus y_2 \oplus \dots \oplus y_q$。

所以选定 $p_i$ 不是最优的方式。

---

对于第二个问题，显然会存在 $p_i \not\in S'$，并且有 $x_1,x_2,\dots,x_k \in S'$，使得 $x_1 \oplus x_2 \oplus \dots \oplus x_k = p_i$，即 $x_1 = p_i \oplus x_2 \oplus \dots \oplus x_k$，即 $p_i \oplus x_2 \oplus \dots \oplus x_k = x_1$。又因为 $p_i$ 不能被凑出，所以 $x_1,x_2,\dots,x_k$ 中一定有一个元素不在 $S$ 中。

那么，对于所有的 $z \in [1,2^n)$ 都存在 $y_1,y_2,\dots,y_q \in S'$，使得 $y_1 \oplus y_2 \oplus \dots \oplus y_q = z$，这里假令 $x_1 = y_1$。那么有：

$$
z = x_1 \oplus y_2 \oplus y_3 \oplus \dots \oplus y_q = p_i \oplus x_2 \oplus \dots \oplus x_k \oplus y_2 \oplus y_3 \oplus \dots \oplus y_q
$$

所以即使 $S'$ 中没有 $x_1$，但加上 $p_i$ 依旧能使得条件成立。

又因为此时 $S$ 中没有 $x_1$，所以 $c_{p_i} \leq c_{x_1}$，因此选 $p_i$ 更优。

---

但是这个复杂度看似是 $\Theta(m^2)$ 的，其中 $m = 2^n$。但是其实是 $\Theta(nm)$ 的。

不难发现最多选出 $n$ 个数就能将 $[1,2^n)$ 中的所有数凑齐。

# Code

```cpp
#include <bits/stdc++.h>
#define re register
#define int long long

using namespace std;

const int N = 1e5 + 10;
int n,m,ans;
bool vis[N];

struct point{
    int x,id;

    friend bool operator <(const point &a,const point &b){
        return a.x < b.x;
    }
}arr[N];

inline int read(){
    int r = 0,w = 1;
    char c = getchar();
    while (c < '0' || c > '9'){
        if (c == '-') w = -1;
        c = getchar();
    }
    while (c >= '0' && c <= '9'){
        r = (r << 3) + (r << 1) + (c ^ 48);
        c = getchar();
    }
    return r * w;
}

signed main(){
    n = read();
    m = (1ll << n) - 1;
    for (re int i = 1;i <= m;i++){
        arr[i].x = read();
        arr[i].id = i;
    }
    sort(arr + 1,arr + m + 1);
    for (re int i = 1;i <= m;i++){
        if (vis[arr[i].id]) continue;
        ans += arr[i].x;
        vis[arr[i].id] = true;
        for (re int j = 1;j <= m;j++) vis[j ^ arr[i].id] |= vis[j];
    }
    printf("%lld",ans);
    return 0;
}
```

---

### 题解 3：题解：AT_abc236_f [ABC236F] Spices

- 作者：fzitb7912（UID 1238611）
- 发布时间：2024-10-22 15:04
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ywhrkqr1

题解摘自 [CSP2024 前做题情况](https://www.luogu.com.cn/article/0b5hlxos)。

## 分析

考虑将代价从小到大排序。因为我们要将 $[1,2^n-1]$ 这些数全部凑出来，而线性基刚好是维护这个的，所以直接用线性基板子。如果一个数 $x$ 成功插入，则将代价加上即可。

接下来给出最优性证明。根据线性基的性质，可知在能够凑出 $[1,2^n-1]$ 的情况下，所使用的数的数量是最少的。那么，如果有另一种方案 $S'$ 的代价小于当前方案 $S$ 的代价，对其进行分类讨论：

1. $|S|=|S'|$，由于我们是按照代价从小到大排序，所以数量相同的情况下，一定不存在 $S'$。
2. $|S|>|S'|$，不满足线性基性质。
3. $|S|<|S'|$，既然 $S'$ 选择的数量多且代价更小，那肯定在插入数的时候我们遗漏的一些数。因为 $S'$ 中一定存在下标 $i$，使得 $S'_i<S_i$。那么如果没有遗漏，代价为 $S'_i$ 的数我们应该先插入，不可能先插入了代价为 $S_i$ 的数。所以不满足插入流程。

所以该算法一定能够求解最小代价。时间复杂度 $O(2^nn)$。

## 代码

```cpp
il void solve(){
	n=(1ll<<rd)-1;
	for(re int i=1;i<=n;++i) a[i]={i,rd};
    sort(a+1,a+n+1);
    for(re int i=1;i<=n;++i)
    	if(d.Insert(a[i].x)) ans+=a[i].val;
	printf("%lld\n",ans);
	return ;
}
```

---

### 题解 4：题解：AT_abc236_f [ABC236F] Spices

- 作者：Zheng_iii（UID 938374）
- 发布时间：2024-10-01 20:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pzs6ia6n

今天 **2024 秋令营 Day1** 的 **贪心** 例题，来解释一下这道题贪心的思路。

首先输入一个整数 $n$，表示需要处理的数字数量为 $2^n - 1$，随后输入每个编号的代价，并将代价和编号存储在数组 $a$ 中。接着，对代价进行排序，以便在后续处理中优先选择代价较小的数字。然后，使用一个 $vis$ 数组来标记哪些编号已经被选择，对于每个未选择的编号，选择它并将其代价加入总代价中，同时通过异或操作更新 $vis$ 数组，以标记出可以由当前选择的编号生成的所有编号。最后，程序输出计算得到的最小代价。

**最后上一下代码。**
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
const int maxn= 1e5+10;
int vis[maxn], n; // vis数组用于记录已选择的编号，n是输入的数字数量
ll ans; // 用于存储最终的最小代价
pair<int,int> a[maxn]; // 数组a存储每个数字的代价和对应的编号

int main() {
    scanf("%d", &n); // 输入n，表示2的n次方
    n = 1 << n; // 计算2^n的值
    for (int i = 1; i < n; i++) {
        scanf("%d", &a[i].first); // 输入代价，存入a数组的first部分
        a[i].second = i; // 将编号存入a数组的second部分
    }
    
    sort(a + 1, a + n); // 按照代价排序，从小到大
    vis[0] = 1; // 初始化vis数组，标记编号0已被选择

    for (int i = 1; i < n; i++) { // 遍历每个数字
        if (vis[a[i].second]) continue; // 如果该编号已被选择，跳过

        ans += a[i].first; // 将当前代价加到总代价中

        for (int j = 0; j < n; j++) { // 更新vis数组
            if (vis[j]) // 如果j编号已被选择
                vis[j ^ a[i].second] = 1; // 将j与当前编号的异或结果标记为已选择
        }
    }

    printf("%lld\n", ans); // 输出最终的最小代价
    return 0;
}
```

---

### 题解 5：题解：AT_abc236_f [ABC236F] Spices

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-08-07 15:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f7w14uw4

## 思路

贪心，按照 $c_i$ 从小到大排序，然后依次尝试将它们加入线性基，若加入成功，则选择此香料。

:::info[证明]
当一个香料加入线性基成功时，代表它的加入可以提升调配出的辣度的多样性，而且由于我们按照价格排序了，所以它是最便宜的；当一个香料加入线性基失败时，代表它的加入无法提升调配出的辣度的多样性，就不需要购买它了。
:::

## 代码

```cpp
#include<iostream>
#include<algorithm>
#include<cstring>
using namespace std;

typedef unsigned int uint;
typedef long long lld;
struct Basis{
	static const int M = 31;
	uint a[M+1];
	void clear(){
		memset(a,0,sizeof a);
	}
	Basis(){
		clear();
	}
	bool insert(uint x){
		for(int i = M; i >= 0; i--){
			if(x>>i & 1){
				if(a[i]){
					x ^= a[i];
				}else{
					a[i] = x;
					return true;
				}
			}
		}
		return x;
	}
	uint query_max(){
		uint ans = 0;
		for(int i = M; i >= 0; i--){
			ans = max(ans,ans^a[i]);
		}
		return ans;
	}
}b;
struct Node{
	lld v;
	uint id;
}a[100100];

int main(){
	int n;
	lld s = 0;
	cin>>n;
	n = (1<<n)-1;
	for(int i = 1; i <= n; i++){
		cin>>a[i].v;
		a[i].id = i;
	}
	sort(a+1,a+n+1,[](Node a,Node b){
		return a.v < b.v;
	});
	for(int i = 1; i <= n; i++){
		s += a[i].v*b.insert(a[i].id);
	}
	cout<<s;
	return 0;
}
```

---

### 题解 6：题解：AT_abc236_f [ABC236F] Spices

- 作者：Walter_Fang（UID 609249）
- 发布时间：2024-10-09 16:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8u14jp9j

贪心好题。题意不再赘述。

### 思路
将 $c$ 数组升序排序，并依次判断每个数 $x$。若 $x$ 可被已被取的数字异或得出，则不取 $x$，否则比取。

### 正确性证明
若 $x$ 可被已取的数异或得出，那么显然不用取。若不可被异或得出，则之后定存在取的 $y$ 使得组合出 $x$ 必要取 $y$，故取 $x$ 定不劣。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=(1<<16)+10;
ll t,n,i,j,ans,a[N],p[N],f[N];
int main(){
	cin>>t;n=(1<<t)-1;f[0]=1;
	for(i=1;i<=n;i++)cin>>a[i],p[i]=i;
	stable_sort(p+1,p+1+n,[](int x,int y){return a[x]<a[y];});
	for(i=1;i<=n;i++)
		if(!f[p[i]]){
			ans+=a[p[i]];
			for(j=0;j<=n;j++)f[j^p[i]]|=f[j];
		}
	cout<<ans;
}
```

---

### 题解 7：题解：AT_abc236_f [ABC236F] Spices

- 作者：xyyqwq（UID 366516）
- 发布时间：2024-10-02 13:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fesnqpqm

### Solution
贪心。按 $c_i$ 从小到大排序，如果当前数 $p_i$ 能被之前的表示出，则不选，否则一定选。以下是证明。$\\$
令现在已选的数集合为 $S$。若一个数能被之前表示出来，那么显然一定不优。若不能表示 $p_i$，则一定要在后选出 $x_{1 \sim t}$ 使得 $x \cup S$ 可以表示出 $p_i$，而我们已经将代价由小到大排序，所以选择 $x$ 一定不如选 $p_i$。贪心正确性得证。$\\$
对于维护可以表示出数的集合 $A$，每次将 $A$ 中与 $p_i$ 异或的结果加入 $A$。于是加入一次是 $\mathcal O(2^n)$ 的。以下证明最多加入 $n$ 个数即可表示完 $1 \sim 2^n-1$。$\\$
首先，对于 $A$ 中一个数 $q$，则 $p_i \operatorname{xor} q \not \in A$。考虑反证，若在 $A$ 中，由于异或运算的性质，$p_i$ 可以被 $S$ 表示出，矛盾。所以每次 $A$ 集合元素数量翻倍，即最多加入 $n$ 个数。$\\$
综上，我们以 $\mathcal O(n2^n)$ 解决了该问题。

```cpp
void mian() {
	scanf("%d", &n);
	for (int i = 1; i < 1 << n; i ++ ) scanf("%d", &c[i]), p[i] = i;
	sort(p + 1, p + (1 << n), [](int x, int y) { return c[x] < c[y]; });
	buc[0] = 1; LL res = 0;
	for (int i = 1; i < 1 << n; i ++ ) {
		if (!buc[p[i]]) {
			res += c[p[i]];
			for (int j = 0; j < 1 << n; j ++ ) buc[j ^ p[i]] |= buc[j];
		}
	} printf("%lld\n", res); return void();
}
```

---

### 题解 8：题解：AT_abc236_f [ABC236F] Spices

- 作者：EyesDragon（UID 1146005）
- 发布时间：2026-08-07 15:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n5rk2gsu

## 解题思路
首先考虑贪心。

注意到如果一种香料的编号能被表示成其他香料的异或和，那么就不用买这种香料了。

所以我们把香料按价钱从小到大排序，然后遍历每种香料，如果编号不能被之前（更便宜）的香料的编号的异或和表示，则购买此香料，将它的价格加入答案。

然后如何判断一种香料的编号能不能被之前的香料的编号的异或和表示呢？

我们可以很快想到线性基，而且就是线性基模板。

然后这题就做完了。

code:
```cpp
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;

const int max_log = 20;
struct Basis{
	int basis[max_log+5];
	void ins(int x){
		for (int i = max_log;i >= 0;i--){
			if ((x >> i) & 1){
				if (!basis[i]){
					basis[i] = x;
					return;
				}
				x = x ^ basis[i];
			}
		}
	}
	bool check(int x){
		for (int i = max_log;i >= 0;i--){
			if ((x >> i) & 1){
				if (!basis[i]){
					return false;
				}
				x = x ^ basis[i];
			}
		}
		return true;
	}
}B;

struct T{
	int id,x;
}a[70005];

bool cmp(T x,T y){
	return x.x < y.x;
}

int n;

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin >> n;
	n = (1 << n) - 1;
	for (int i = 1;i <= n;i++){
		cin >> a[i].x;
		a[i].id = i;
	}
	sort(a+1,a+n+1,cmp);
	int ans = 0;
	for (int i = 1;i <= n;i++){
		if (B.check(a[i].id)) continue;
		B.ins(a[i].id);
		ans += a[i].x;
	}
	cout << ans;
}
```

---

### 题解 9：Spices

- 作者：nytyq（UID 1028839）
- 发布时间：2025-10-17 23:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c75xil1b

下文中形如 $\oplus S$ 一类的均表示集合 $S$ 的所有值的按位异或的值。

其实想到对于 $c_i$ 从小到大就差不多了，随便往异或贪心上面想想好像可以了。就是证明有点难，但可以感性理解。

具体地，将所有 $c_i$ 排序之后选择，设当前选择集合为 $S$，若存在当前备选的香料编号为 $K=\displaystyle \oplus_{\text{x} \in \text{S}} \displaystyle {x} $，那么显然不选择更优。

显然有一个细节是直接求是否可代替时间复杂度错了，但是我们在加入编号 $p_i$ 之后可以直接跟着 $S$ 里面的数先求一遍。

考虑证明这两件事：
1. 如果 $p_i$ 可被表示，那么加其一定不优。
2. 如果 $p_i$ 不可被表示，那么加其一定更优。

对于 $1$：

假设对于某个数 $p_i$，其可表示为 $s_1 \oplus s_2 \oplus ... \oplus s_t$，那么对于某一个数 $z$ 其为 $s_{i_1}  \oplus s_{i_2} \oplus ... \oplus p_i$，我们一定可以将其表示为 $s_{i_1}  \oplus s_{i_2} \oplus ... \oplus s_1 \oplus s_2 \oplus ... \oplus s_t$，所以不优。

对于 $2$：

假设当前有 $p_i$ 不在集合 $S$ 之中，那么一定有 $x_1 \oplus x_2 \oplus ... \oplus x_k=p_i$ 中必然有一个 $x_i(1 \le i \le k)$ 不在 $S$ 之中，那么变换一下就是 $x_1=p_i \oplus x_2 \oplus ... \oplus x_k$，考虑有集合 $ Y \in S$，假设 $y_1=x_1$，那么对于 $ \displaystyle \oplus Y_t$ 可替换为 $p_i \oplus x_2 \oplus ... \oplus x_k \oplus Y_2 \oplus ... \oplus Y_t$，那么 $p_i$ 有的话就可以代替 $x_1$ 凑出这个式子。那么考虑到按 $c$ 从小到大排序，如果当前第一次出现那么一定小于其后面的所有数，直接选一定不劣。

---

