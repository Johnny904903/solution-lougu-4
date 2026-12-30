# AT_abc253_g [ABC253G] Swap Many Times

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc253_g

## 题目描述

对于 $2$ 以上的整数 $N$，满足 $1 \leq x < y \leq N$ 的整数对 $(x, y)$ 一共有 $\frac{N(N-1)}{2}$ 个。

将这些整数对按字典序从小到大排列后，第 $L$ 个、第 $L+1$ 个、$\ldots$、第 $R$ 个分别记作 $(x_1, y_1), \dots, (x_{R-L+1}, y_{R-L+1})$。对于数列 $A = (1, 2, \dots, N)$，依次对 $i = 1, \dots, R-L+1$ 执行以下操作：

- 交换 $A_{x_i}$ 和 $A_{y_i}$。

请输出所有操作结束后得到的 $A$。

此外，$(a, b)$ 在字典序上小于 $(c, d)$，当且仅当以下任一条件成立：

- $a < c$
- $a = c$ 且 $b < d$

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $L$ $R$

## 输出格式

请输出操作结束后 $A$ 的所有元素，用空格分隔，输出一行。

## 样例

### 样例输入 #1

```text
5 3 6
```

### 样例输出 #1

```text
5 1 2 3 4
```

### 样例输入 #2

```text
10 12 36
```

### 样例输出 #2

```text
1 10 9 8 7 4 3 2 5 6
```

## 提示

## 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq L \leq R \leq \frac{N(N-1)}{2}$
- 输入均为整数

## 样例解释 1

满足 $1 \leq x < y \leq N$ 的整数对按字典序排列后，第 $3, 4, 5, 6$ 个分别为 $(1, 4), (1, 5), (2, 3), (2, 4)$。依次进行操作后，$A$ 的变化如下：

$(1, 2, 3, 4, 5) \rightarrow (4, 2, 3, 1, 5) \rightarrow (5, 2, 3, 1, 4) \rightarrow (5, 3, 2, 1, 4) \rightarrow (5, 1, 2, 3, 4)$。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[题解]AT_abc253_g [ABC253G] Swap Many Times

- 作者：WaterSun（UID 383395）
- 发布时间：2023-08-21 23:41
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/uy63kxcc

# 思路

首先，不难看出一个规律，就是对于一个序列 $a$，如果它将操作所有以 $x$ 为第一关键字的二元组，那么序列的 $a_{x \sim n}$ 将循环右移一位。（注意，在这里的 $x$ 指的是在 $1 \sim (n - 1)$ 中的任意一个定值）

那么，我们就可以将编号分别为 $l \sim r$ 的这些二元组分为三组：

1. $(x_1,y_1) \sim (x_1,n)$，其中 $(x_1,y_1)$ 为编号为 $l$ 的二元组。

2. $(x_1 + 1,x_1 + 2) \sim (x_2,n)$，其中 $(x_2,n)$ 为编号不大于 $r$ 的最后一个完整操作区间的最后一个二元组。（完整操作区间表示对于一个 $x$，$(x,x + 1) \sim (x,n)$ 都会被取到的二元组区间）

3. $(x_2 + 1,x_2 + 2) \sim (x_2 + 1,y_2)$，其中 $(x_2 + 1,y_2)$ 为编号为 $r$ 的二元组。

然后分别维护这三种情况即可：

1. 首先，定义 $sum_i = \sum_{j = 1}^{n - i}(n - j)$，那么，我们可以二分得出二元组 $(x_1,y_1)$，然后暴力维护 $(x_1,y_1) \sim (x_1,n)$ 即可。时间复杂度 $\Theta(n)$。

2. 由上文的规律，我们只需要将每种状态循环右移一位即可，时间复杂度 $\Theta(n \sqrt n)$，考虑优化。在这里先举一个[例子](https://www.luogu.com.cn/paste/hl0138yf)，那么我们可以用两个 `vector` $A,B$ 维护此过程（其中 $A$ 表示循环右移时最后的元素走到序列前面的元素，$B$ 表示循环右移时没有走到序列前面的元素），对于每一次循环右移，都会将 $B$ 中的最后一个元素放在 $A$ 的末尾，时间复杂度 $\Theta(\sqrt n)$。然后将 $A,B$ 拼起来得到当前序列 $a$。**需要注意的是，$B$ 的初始状态是将 $x_1 \sim n$ 放入，因为在 $x_1$ 之前的根本不会动。**

3. 将剩下的操作次数全部花光即可。

# code

```cpp
#include <bits/stdc++.h>
#define int long long
#define re register

using namespace std;

const int N = 2e5 + 10;
int n,l,r;
int sum[N],arr[N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 1) + (r << 3) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

inline void init(){//预处理 sum 数组 
	for (re int i = 1,k = n - 1;i < n;i++,k--) sum[i] = sum[i - 1] + k;
}

signed main(){
	n = read();
	l = read();
	r = read();
	init();
	for (re int i = 1;i <= n;i++) arr[i] = i;
	int a = lower_bound(sum + 1,sum + n/*注意这里只能不能写 + 1，因为 sum[n] = 0，加上后 sum 数组不有序无法二分*/,l) - sum;//找出 (x1,y1) 
	int b = a + l - sum[a - 1];
	int cnt = 1;
	while (cnt <= (r - l + 1) && b <= n){//暴力维护 (x1,y1) ~ (x1,n) 
		swap(arr[a],arr[b]);
		cnt++;
		b++;
	}
	int i = a + 1;
	vector<int> A,B;//维护中间完整段 
	for (re int j = i;j <= n;j++) B.push_back(arr[j]);
	while (sum[i] <= r && i < n){
		if (B.empty()) break;
		A.push_back(B.back());
		B.pop_back();
		i++;
	}
	for (auto x:A) arr[++a] = x;//更新新的序列 
	for (auto x:B) arr[++a] = x;
	cnt = r - sum[i - 1];
	for (int j = 1,k = i + 1;j <= cnt && k <= n;j++,k++) swap(arr[i],arr[k]);//暴力维护剩余的操作次数 
	for (re int i = 1;i <= n;i++) printf("%lld ",arr[i]);
	return 0;
}
```

---

### 题解 2：[ABC253G] Swap Many Times 题解

- 作者：Erinyes（UID 444235）
- 发布时间：2022-11-04 18:51
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ema8frev

## 思路

考虑如下的一个序列：

$$1,2,3,4,5$$

我们把 $l=1,r=2\sim5$ 的操作都执行一遍，则原序列变为：

$$5,1,2,3,4$$

可以发现 $1\sim4$ 每个数都向后移了一位，第 $5$ 个数移到了第一个位置。

再试着把 $l=2,r=3\sim5$ 的操作都执行一遍，原序列变为：

$$5,4,1,2,3$$

发现同样满足刚才的性质，把 $2\sim3$ 每个数向后移一位，$4$ 移到第 $2$ 个位置。

我们分析一下对于 $n=5,l=3,r=8$ 需要进行的操作：

$$(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)$$

发现 $l=2$ 的操作是完整的，即 $r$ 取遍所有合法的数。所以不难想到一个简单的思路：把完整的操作一起处理，再进行不完整的操作即可。

## 实现

首先不难发现对于一个 $l$，合法的 $r$ 是 $l+1\sim n$，所以每一个 $l$，共有 $n-l$ 个合法的 $r$。

```cpp
//记录完整操作的前缀和，用来后续二分查找
for(int i=1;i<=n;i++) sum[i]=sum[i-1]+n-i;
```
- 找到完整操作之前与之后的位置

```cpp
int lpos=lower_bound(sum+1,sum+n+1,l)-sum;
int rpos=lower_bound(sum+1,sum+n+1,r)-sum;
```
- 处理不完整的操作

既然我们已经找到两段的 $l$ 了，而每段的个数是 $\Theta(n)$ 级别的，所以直接暴力交换就可以了。

```cpp
//前
for(int i=1;i<=sum[lpos]-l+1;i++) swap(a[lpos],a[lpos+l-sum[lpos-1]+i-1]);
//后
for(int i=1;i<=r-sum[rpos-1];i++) swap(a[rpos],a[rpos+i]);
```
但是这里有一个小问题，如果题目给出的 $l$ 和 $r$ 所对应的操作的 $l$ 是相同的，即在一个块里，两段就会出现重叠，所以需要特殊处理。

```cpp
//其实比较类似于分块算法的处理
if(sum[lpos]>=r){
	//暴力交换
	for(int i=l;i<=r;i++) swap(a[lpos],a[lpos+i-sum[lpos-1]]);
	for(int i=1;i<=n;i++) cout<<a[i]<<' '; cout<<endl;
	return 0;
}
```


- 处理完整的操作

这里发现一个问题，单个完整操作也是 $\Theta(n)$，总共 $\Theta(n^2)$，不能接受。

所以考虑把多个完整操作一起处理。

回到刚才的序列 $1\sim5$，把 $l=1\sim3$ 的完整操作都执行一遍：

$$1,2,3,4,5 \longrightarrow 5,1,2,3,4 \longrightarrow 5,4,1,2,3 \longrightarrow 5,4,3,1,2$$

可以发现进行 $l=p\sim q$ 的完整操作就是把原序列 $p\sim q-1$ 每个数向后移动 $n-q+1$ 位，然后将 $q\sim n$ 每个数倒序放进 $p\sim p+(n-q)$ 每个位置里。

$$1,2,3,4,5$$

$$?,?,?,?,? \longrightarrow ?,?,?,1,2 \longrightarrow 5,4,3,1,2$$

```cpp
//p=x,q=x+tot-1
int x=lpos+1,tot=rpos-1-lpos;
for(int i=x;i+tot<=n;i++) b[i+tot]=a[i];
for(int i=x;i<=x+tot-1;i++) b[i]=a[n-(i-x+1)+1];
for(int i=x;i<=n;i++) a[i]=b[i];
```
## 代码

注意 $l$ 和 $r$ 都是 $\Theta (n^2)$ 级别的，有可能爆 `int`，所以要开 `long long`。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define int long long
using namespace std;
int n,l,r;
int a[200005],b[200005],sum[200005];
signed main(){
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>l>>r;
    for(int i=1;i<=n;i++) a[i]=i;
    for(int i=1;i<=n;i++) sum[i]=sum[i-1]+n-i;
    int lpos=lower_bound(sum+1,sum+n+1,l)-sum;
    int rpos=lower_bound(sum+1,sum+n+1,r)-sum;
    if(sum[lpos]>=r){
        for(int i=l;i<=r;i++) swap(a[lpos],a[lpos+i-sum[lpos-1]]);
        for(int i=1;i<=n;i++) cout<<a[i]<<' '; cout<<endl;
        return 0;
    }
    for(int i=1;i<=sum[lpos]-l+1;i++) swap(a[lpos],a[lpos+l-sum[lpos-1]+i-1]);
    int x=lpos+1,tot=rpos-1-lpos;
    for(int i=x;i+tot<=n;i++) b[i+tot]=a[i];
    for(int i=x;i<=x+tot-1;i++) b[i]=a[n-(i-x+1)+1];
    for(int i=x;i<=n;i++) a[i]=b[i];
    for(int i=1;i<=r-sum[rpos-1];i++) swap(a[rpos],a[rpos+i]);
    for(int i=1;i<=n;i++) cout<<a[i]<<' '; cout<<endl;
    return 0;
}
```

---

### 题解 3：题解：AT_abc253_g [ABC253G] Swap Many Times

- 作者：Elairin176（UID 592238）
- 发布时间：2024-12-20 21:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f4lr8wti

[洛谷 Link](https://www.luogu.com.cn/problem/AT_abc253_g)   
[Atcoder Link](https://atcoder.jp/contests/abc253/tasks/abc253_g)    
## 前言
为啥题解清一色是找性质呢？其实这道题可以直接暴力 ds 的，就是复杂度劣一些。   
## 解法
我们注意到，一段形如 $(i,l),(i,l+1),\dots,(i,r)$ 的操作等价于对 $a_i$ 和 $a_l,a_{l+1},\dots,a_r$ 作循环右移。形式化地：   
- $a'_i=a_r$
- $a'_l=a_i$
- $a'_p=a_{p-1}(l<p\le r)$

那么我们对于这个操作直接上平衡树就行了，复杂度 $\mathcal{O}(n\log n)$。   
这里我采用 FHQ Treap 实现。这里仅展示循环移位部分，其他部分请读者自行实现：   

```cpp
ll s=0,l,r;
for(int i=1;i<=n;i++){
  s+=n-i;
  if(s>=lp){
    l=n-s+lp;r=n;
    if(s>=rp) r=n-s+rp;
    //i l~r
    int r1,r2,r3,r4,r5,r6;
    split(r1,r2,l-1,rt);
    split(r2,r3,r-l+1,r2);
    split(r2,r6,r-l,r2);
    split(r1,r4,i-1,r1);
    split(r4,r5,1,r4);
    //r1 -> 1~i-1  r4 -> i r5 -> i+1~l-1
    //r2 -> l~r-1 r6 -> r r3 -> r+1~n
    rt=merge(r1,r6);
    rt=merge(rt,r5);
    rt=merge(rt,r4);
    rt=merge(rt,r2);
    rt=merge(rt,r3);
    if(s<rp) lp=s+1;
    else break;
  }
}
```

---

### 题解 4：[ABC253G] Swap Many Times

- 作者：highkj（UID 381053）
- 发布时间：2023-08-22 08:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/glljj3lt

# 思路
~~这道题需要一定的代码能力~~。

我们首先能发现一个规律，就是对于每一个第一位的数字若为 $i$ 那么一共有 $n-i$ 个以 $i$ 开头的，那么我们就可以先把 $l$ 和 $r$ 分别以谁为开头几录下来，然后若开头相同直接变就行，若不相同则要分三步。

- 我们把以 $x$（就是 $l$ 的第一个数） 为开头，第二位为 $l\sim n$ 的直接变一下即可。

具体代码为这样。
```cpp
rep(i,l,n) swap(a[x],a[i]);
```

- 然后我们可以发现在中间可能会存在一些完整的变化，就是第一位为 $i$ 的所有二元组都被包含在其中，那么我们就要来找一下规律了。

当原序列为 $1\;2\;3\;4\;5$ 那么我们在将首位为 $1$ 的变化完之后就能得到一个序列 $5\;1\;2\;3\;4$ 那么规律不就来了吗。我们若将首位为 $i$ 的变化完，就是讲 $a_i\sim a_n$ 整体右移一位。

这里我们若直接暴力右移会超时，所以我们再来整体起来找规律，当我们原串为 $1\;2\;3\;4\;5$ 是我们将 $1,2$ 的全部变完，那么我们就可以得到一个为 $5\;4\;1\;2\;3$ 这不就是把后面的数提到前面去要变的次数个吗，然后在将剩下的往后放即可。

这里可能口述有一些难懂，这里参考一下代码和注释。
```cpp
rep(i,bg+1,eg-1) s[++cc]=a[n-cnt++];//先把后面的数存下来
int l=n-(eg-1-(bg+1)+1)-bg;//将前面要右移的长度算出来
int tot=bg+l;//找到要右移的数的最后一位
rep1(i,n,bg+cnt+1) a[i]=a[(tot--)];//将所有右移了
int bv=false;
rep(i,bg+1,eg-1) a[i]=s[++bv];//将之前存下的给出来
```
- 这里的第三个操作其实和第一个没有本质上的区别就是讲以 $y$ 为第一位的最后几个给和上面一样操作了即可。
# 代码
```cpp
#include <bits/stdc++.h>
#define int long long
#define ri register int
#define rep(i,x,y) for(ri i=x;i<=y;i++)
#define rep1(i,x,y) for(ri i=x;i>=y;i--)
#define il inline
#define fire signed
using namespace std ;
void print(int x) {
	if(x>=10) print(x/10);
	putchar(x%10+'0');
}
#define gcd(x,y) __gcd(x,y)
#define lcm(x,y) x*y/gcd(x,y)
int n,l,r;
int cnt,bg,eg,now;
int yu1,yu2,a[500100];
int s[500100];
fire main() {
	cin>>n>>l>>r;
	rep1(i,n-1,1) {
		now+=i;
		cnt++;
		if(now>=l&&!bg) bg=cnt,yu1=l-(now-i);
		if(now>=r&&!eg) {
			eg=cnt;
			yu2=r-(now-i);
			break;
		}
	}
	rep(i,1,n) a[i]=i;
	if(eg==bg) {
		rep(i,bg+yu1,bg+yu2) swap(a[bg],a[i]);
		rep(i,1,n) cout<<a[i]<<" ";
	} else {
		rep(i,bg+yu1,n) swap(a[bg],a[i]);
		int cnt=0,cc=0;
		rep(i,bg+1,eg-1) s[++cc]=a[n-cnt++];
		int l=n-(eg-1-(bg+1)+1)-bg;
		int tot=bg+l;
		rep1(i,n,bg+cnt+1) a[i]=a[(tot--)];
		int bv=false;
		rep(i,bg+1,eg-1) a[i]=s[++bv];
		rep(i,eg+1,eg+yu2) swap(a[eg],a[i]);
		rep(i,1,n) cout<<a[i]<<" ";
	}
	return false;
}
```

---

### 题解 5：题解：AT_abc253_g [ABC253G] Swap Many Times

- 作者：#SUSPENDED#（UID 1836843）
- 发布时间：2026-07-30 23:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9ohky94f

温馨提示：本题解简单易懂，但代码量极大。

[AtCoder 题目链接](https://atcoder.jp/contests/abc253/tasks/abc253_g)。

[洛谷题目链接](https://www.luogu.com.cn/problem/AT_abc253_g)。

本题知识点链接：[平衡树（FHQ-Treap）](https://oiwiki.com/ds/treap/)。

## 题目简述

题目就是说给了一个有 $N$ 个数字的序列 $A = (1, 2, \dots, N)$。

让你给所有满足 $1\leq x<y\leq N$ 的整数对 $(x,y)$ 按字典序排序后，取出第 $L$ 到第 $R$ 个对。按顺序对每个 $(x_i,y_i)$，交换 $A_{x_i}$ 和 $A_{y_i}$。答案让你求最终序列。

## 代码思路

其中**字典序排序**就是先按 $x$ 从小到大，$x$ 相同的时候按 $y$ 从小到大。因此所有的整数对可以分组为：
- $x=1$：$(1,2), (1,3), \dots, (1,N)$ 共 $N-1$ 个。
- $x=2$：$(2,3), (2,4), \dots, (2,N)$ 共 $N-2$ 个。
- $\dots$。
- $x=N-1$：$(N-1,N)$ 共 $1$ 个。

可以发现，对于一个固定的 $x$，这个操作等价于把 $A_x$ 依次与 $A_{x+1}, A_{x+2}, \dots, A_N$ 进行交换，效果是把 $A_x$ 移到这段的末尾，其他元素整体左移一位。

所以如果某组 $x$ 的 $y$ 范围覆盖完整区间 $[x+1,N]$，其实就等于数组 $A[x\dots N]$ 循环左移一位！而不完整的首尾两组单独处理就可以了。

我们先手推一下样例试试看：

$N=5,L=3,R=6$。

那么序列一开始就是：
$$
1,2,3,4,5
$$
$L$，$R$ 之间的整数对有这么几个：$(1,4)$ $(1,5)$ $(2,3)$ $(2,4)$。

开始对序列进行操作：

$$1,2,3,4,5$$
$$\downarrow$$
$$4,2,3,1,5$$
$$\downarrow$$
$$5,2,3,1,4$$
$$\downarrow$$
$$5,3,2,1,4$$
$$\downarrow$$
$$5,1,2,3,4$$

可以看到：第一组 $x=1$ 操作了 $(1,4)(1,5)$，把 $A_1$ 移动到了原 $A_5$ 的位置；第二组 $x=2$ 操作了 $(2,3)(2,4)$，把 $A_2$ 移动到了原 $A_4$ 的位置。每一步都符合把 $A_x$ 插入到 $y$ 范围末尾的规律。

---

再举一个**不覆盖完整区间**的例子用于理解。还是 $N=5$，取 $L=2$，$R=4$。此时的整数对有：$(1,3)$ $(1,4)$ $(1,5)$。

注意这一组的 $x=1$，完整区间应该是 $y \in [2,5]$，但这里缺了 $(1,2)$，所以是不完整的。

序列一开始是：
$$1,2,3,4,5$$

开始对序列进行操作：
- 交换 $A_1$ 和 $A_3$：
$$3,2,1,4,5$$
- 交换 $A_1$ 和 $A_4$：
$$4,2,1,3,5$$
- 交换 $A_1$ 和 $A_5$：
$$5,2,1,3,4$$

最终序列：$5,2,1,3,4$

---

我们发现原本的 $A_1=1$ 被依次交换，最终停在了位置 $3$。而 $A_3,A_4,A_5$ 整体左移了一位，变成了 $A_2,A_3,A_4$。$A_2=2$ 因为没有被操作波及，始终留在原位。

可以看出，不完整时就是**把 $A_x$ 插入到 $y$ 范围的末尾，中间的 $A_{x+1} \sim A_{y_{ed}}$ 整体左移**，其余部分不动。完整区间只是 $y_{ed}=N$ 的特殊情况。

---

可是 $N$ 最大到 $2\times10^5$，它所有整数对的总数最多有 $2\times10^{10}$ 个，所以不能直接枚举。那我们要怎么求 $L,R$ 之间的整数对呢？

发现第 $x$ 组恰有 $N-x$ 个数对，因此可以用前缀和的想法，来快速确定 $L$ 和 $R$ 分别落在哪一组，以及是该组中的第几个。

#### 前缀和具体做法
1. 我们维护一个变量 $sum$ 表示前 $x-1$ 组已经累计了多少个整数对。
2. 从 $x=1$ 到 $N-1$ 遍历，第 $x$ 组大小 $sz = N-x$。
3. 如果 $x_L$ 还没找到，且 $sum+sz\ge L$，则说明 $L$ 落在第 $x$ 组，此时 $x_L=x$，$off_L=L-sum$。同理，若 $sum + sz \ge R$，则 $x_R = x$，$off_R = R - sum$，就可以提前结束循环。
4. 否则 $sum$ 累加 $sz$，继续下一组。

这样只需 $O(N)$ 时间就能定位出 $x_L, x_R, off_L, off_R$。

---

只要有了起始组和结束组，整个操作区间 $[L,R]$ 就被自然地分成了三段：

### 1. 首段（$x = x_L$）
- 若 $x_L = x_R$（$L,R$ 在同一组内），则处理 $y$ 从 $x_L+off_L$ 到 $x_L+off_R$。
- 若 $x_L \neq x_R$，则处理 $y$ 从 $x_L+off_L$ 到 $N$（即该组剩下的全部）。

效果：$A_{x_L}$ 被插入到 $y$ 范围的末尾，$A_{x_L+off_L} \sim A_{y_{ed}}$ 整体左移一位。

### 2. 中段（$x = x_L+1$ 到 $x_R-1$）
这些组的所有数对全部在 $[L,R]$ 内，每组等价于对子数组 $A[x\dots N]$ 执行一次**循环左移**。共有 $(x_R-1)-(x_L+1)+1 = x_R-x_L-1$ 个完整组。

### 3. 尾段（$x = x_R$）
处理 $y$ 从 $x_R+1$ 到 $x_R+off_R$。效果与首段类似。

---

现在问题变成了：对序列执行若干次区间循环左移和部分区间移动。

首尾两段各只有一组，直接数组暴力移动也才 $O(N)$，没问题。但中段的完整组最多可能有 $N-1$ 个，如果每个都用数组暴力循环左移，总复杂度 $O(N^2)$，显然 $\color{orange}\text{TLE}$。

但我们可以发现循环左移其实就是。先把序列第 $x$ 个元素**抽出来**。然后把抽出的元素**插入到序列末尾**。

这恰好对应了两个操作：
1. **按位置删除**：删掉第 $x$ 个元素，后面元素自动前移。
2. **在末尾插入**：把元素加到序列最后。

如果用数组，这两个操作都需要 $O(N)$ 时间移动大量元素。如果用链表，找到第 $x$ 个位置又需要 $O(N)$ 遍历。

所以我们需要一种既能快速定位到第 $k$ 个位置，又能快速删除和插入的数据结构——这就是平衡树的用武之地！

---

## 平衡树当然是使用我们的 [FHQ-Treap](https://oiwiki.com/ds/treap/)

常见的平衡树有 Splay、AVL、红黑树等，但本题最适合的是 **Treap**，~~因为他的代码最短~~。

### Treap 的核心思想

Treap = Tree（二叉搜索树）+ Heap（堆）：
- 中序遍历的顺序就是序列的当前顺序。
- 父节点的随机优先级大于等于子节点，保证树的期望平衡。

::::success[平衡树 $\text{Code}$]
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int MAXN = 200005;

struct Node {
    int lc, rc, sz, pri, val;
} T[MAXN];
int tot, root;

int newN(int v) {
    ++tot;
    T[tot].val = v;
    T[tot].pri = rand();
    T[tot].sz = 1;
    T[tot].lc = T[tot].rc = 0;
    return tot;
}

void upd(int u) {
    if (u) T[u].sz = 1 + T[T[u].lc].sz + T[T[u].rc].sz;
}

void split(int u, int k, int &l, int &r) {
    if (!u) { l = r = 0; return; }
    int lsz = T[T[u].lc].sz;
    if (k <= lsz) {
        split(T[u].lc, k, l, T[u].lc);
        r = u;
    } else {
        split(T[u].rc, k - lsz - 1, T[u].rc, r);
        l = u;
    }
    upd(u);
}

int merge(int l, int r) {
    if (!l) return r;
    if (!r) return l;
    if (T[l].pri > T[r].pri) {
        T[l].rc = merge(T[l].rc, r);
        upd(l);
        return l;
    } else {
        T[r].lc = merge(l, T[r].lc);
        upd(r);
        return r;
    }
}
```

---

## 核心操作：部分区间移动

对于每组 $x$，操作范围 $y \in [y_{st}, y_{ed}]$。把序列切成五段：
1. $A = [1, x-1]$。
2. $X = [x]$（要移动的元素）。
3. $C = [x+1, y_{st}-1]$（中间不动）。
4. $D = [y_{st}, y_{ed}]$（$y$ 的范围）。
5. $E = [y_{ed}+1, N]$（尾部）。

操作后变为：$A + D_{last} + C + X + D_{rest} + E$。

也就是把 $X$ 插入到 $D$ 的末尾位置。完整区间（$y_{st}=x+1,\ y_{ed}=N$）等价于循环左移。

```cpp
void partial_move(int u, int x, int ys, int ye) {
    int A, rest;
    split(u, x - 1, A, rest);
    int X, rest2;
    split(rest, 1, X, rest2);
    int szC = ys - x - 1;
    int C = 0, rest3 = 0;
    if (szC > 0) split(rest2, szC, C, rest3);
    else { C = 0; rest3 = rest2; }
    int szD = ye - ys + 1;
    int D = 0, E = 0;
    if (szD > 0) split(rest3, szD, D, E);
    else { D = 0; E = rest3; }
    if (!D) {
        root = merge(A, merge(X, merge(C, E)));
        return;
    }
    int Db, lastD;
    split(D, szD - 1, Db, lastD);
    root = merge(A, merge(lastD, merge(C, merge(X, merge(Db, E)))));
}
```

---

## 中序遍历输出结果

Treap 的中序遍历就是当前序列的顺序：

```cpp
void inorder(int u, vector<int> &res) {
    if (!u) return;
    inorder(T[u].lc, res);
    res.push_back(T[u].val);
    inorder(T[u].rc, res);
}
```

---

## 主流程代码

```cpp
void solve() {
    srand(time(0));
    int N; ll L, R;
    scanf("%d%lld%lld", &N, &L, &R);

    // 1. 前缀和定位 L, R
    ll sum = 0;
    int xL = -1, xR = -1, offL = 0, offR = 0;
    for (int x = 1; x < N; ++x) {
        ll sz = N - x;
        if (xL == -1 && sum + sz >= L) {
            xL = x;
            offL = L - sum;
        }
        if (xR == -1 && sum + sz >= R) {
            xR = x;
            offR = R - sum;
            break;
        }
        sum += sz;
    }

    // 2. 建树：初始序列 1, 2, ..., N
    tot = root = 0;
    for (int i = 1; i <= N; ++i)
        root = merge(root, newN(i));

    // 3. 逐组处理
    for (int x = xL; x <= xR; ++x) {
        int y_st = (x == xL) ? (x + offL) : (x + 1);
        int y_ed = (x == xR) ? (x + offR) : N;
        if (y_st <= y_ed)
            partial_move(root, x, y_st, y_ed);
    }

    // 4. 输出结果
    vector<int> ans;
    inorder(root, ans);
    for (int i = 0; i < N; ++i) {
        printf("%d", ans[i]);
        if (i < N - 1) printf(" ");
    }
    printf("\n");
}

int main() {
    int T = 1;
    while (T--) solve();
    return 0;
}
```
::::

## 复杂度分析

| 步骤 | 复杂度 |
|------|--------|
| 定位 $L, R$ | $O(n)$ |
| 建树 | $O(n)$ |
| 每组操作 | $O(\log n)$ |
| 中序遍历输出 | $O(n)$ |

平衡树的主要操作都是 $O(\log n)$。所以本题的时间复杂度就是 $O(n\log n)$。~~和其他题解相比，明显最劣~~。

[AC 记录](https://atcoder.jp/contests/abc253/submissions/77966516)。

### Update
$2026.8.3$ 修改了标题行的问题。

$2026.8.10$ 修改了中文全角标点的问题。

---

### 题解 6：题解：AT_abc253_g [ABC253G] Swap Many Times

- 作者：spire001（UID 998707）
- 发布时间：2024-08-10 09:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2gqm4xnj

## AT_abc253_g 题解

### 前言
本题最大的难度在于代码能力。。。

### 分析
首先发现这个排名 $k$ 的 $(x,y)$ 是可以求的。

然而有左右区间的信息没有太大帮助，所以继续挖掘性质。

发现如果把 $(x,y)$ 的第一个关键字固定的话，那么交换是有规律的。

比如说只交换 $(x, x + 1), (x, x + 2), \cdots, (x, n)$ 的话，我们直接把序列中最后一个数提到前面来，然后把前面的数补到后面去就可以了。

如果是第一个关键字处在某一个范围呢？

如果我们能把这个操作在一次复制中做出来这个题就结束了，很容易发现如果 $(x,y)$ 的 $x$ 在 $[l,r]\cap \Z$ 范围中，那么就把最后 $r-l+1$ 个数提前并翻转就可以了，后面的数复制照旧。

### 代码实现

首先我们需要求 $(x,y)$ 的排名。

采取比好写的倍增法，先跳到最后一个不超过排名的 $x$ 然后确定 $y$。

这部分的代码：

```cpp
PII getk(const LL order)
{
  int pos = 0;

  for (int i = 18; i >= 0; i--)
  {
    if (pos + (1 << i) > n) // 越界判断
      continue;
    int tp = pos + (1 << i);
    if ((LL)(n * 2 - tp - 1) * tp / 2 < order) // 等差数列求和
      pos = tp;
  }

  LL tmp = order - (LL)(n * 2 - pos - 1) * pos / 2;
  pos++; // 下一个数的 first 才是
  return mp(pos, pos + tmp); // 要记得第一个 second 是 first + 1 而不是 1
}
```

然后把 $l,r$ 的不完整的部分暴力交换，中间的完整 $x$ 部分一步搞定即可。

复制时的下标判断有点恶心，但复杂度不是问题，当模拟做即可。

时空复杂度均为线性。

```cpp
#include <iostream>
#include <cstring>
#include <algorithm>
#include <vector>
#include <cassert>
#include <numeric>
#define mp make_pair

using namespace std;

constexpr int N = 200010;

typedef long long LL;
typedef pair<int, int> PII;

int n, a[N];
LL l, r;

PII getk(const LL order)
{
  int pos = 0;

  for (int i = 18; i >= 0; i--)
  {
    if (pos + (1 << i) > n) // 越界判断
      continue;
    int tp = pos + (1 << i);
    if ((LL)(n * 2 - tp - 1) * tp / 2 < order) // 等差数列求和
      pos = tp;
  }

  LL tmp = order - (LL)(n * 2 - pos - 1) * pos / 2;
  pos++; // 下一个数的 first 才是
  return mp(pos, pos + tmp); // 要记得第一个 second 是 first + 1 而不是 1
}

int b[N];
int main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cout.tie(nullptr);

  cin >> n >> l >> r;

  iota(a + 1, a + n + 1, 1); // 初始化

  PII tl = getk(l), tr = getk(r); // 左右边界

  if (tl.first == tr.first) // 两个边界相等，直接暴力
  {
    for (LL i = l; i <= r; i++) // 这个地方我写的其实是 log 的，但是你但凡看了一眼题目就知道怎么优化成线性的。。。
    {
      PII tmp = getk(i);
      swap(a[tmp.first], a[tmp.second]);
    }
    memcpy(b, a, sizeof b);
  }
  else
  {
    for (int i = tl.second; i <= n; i++)
      swap(a[tl.first], a[i]); // 交换
    tl.first++;
    int to_get = tr.first - tl.first;
    memcpy(b + 1, a + 1, sizeof(int) * (tl.first - 1)); // 复制
    memcpy(b + tl.first, a + n - to_get + 1, sizeof(int) * (to_get));
    memcpy(b + tl.first + to_get, a + tl.first, sizeof (int) * (n - tl.first - to_get + 1)); // 下标很细节，需要仔细斟酌
    reverse(b + tl.first, b + tl.first + to_get); // 翻转
    for (int i = tr.first + 1; i <= tr.second; i++)
      swap(b[tr.first], b[i]); // 交换
  }

  for (int i = 1; i <= n; i++)
    cout << b[i] << " \n"[i == n]; // 输出

  return 0;
}
```

---

