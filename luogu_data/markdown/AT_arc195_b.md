# AT_arc195_b [ARC195B] Uniform Sum

- 难度：提高+/省选−（difficulty=4）
- 标签：枚举
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc195_b

## 题目描述

给定两个数列 $ A=(A_1,\dots,A_N) $ 和 $ B=(B_1,\dots,B_N) $。你可以对它们进行以下三种操作，顺序和次数不限：

- 选择一个满足 $ A_i\ =\ -1 $ 的下标 $ i $，将 $ A_i $ 替换为任意非负整数。
- 选择一个满足 $ B_i\ =\ -1 $ 的下标 $ i $，将 $ B_i $ 替换为任意非负整数。
- 将数列 $ A $ 的元素按任意顺序重新排列。

请判断是否可以通过这些操作，使得最终 $ A $ 和 $ B $ 的所有元素均为非负整数，并且满足 $ A_1\ +\ B_1\ =\ A_2\ +\ B_2\ =\ \dots\ =\ A_N\ +\ B_N $。

## 输入格式

输入通过标准输入给出，格式如下：

> $ N $   
> $ A_1 $ $ A_2 $ $ \ldots $ $ A_N $   
> $ B_1 $ $ B_2 $ $ \ldots $ $ B_N $

## 输出格式

若可以通过操作使得 $ A $ 和 $ B $ 的所有元素均为非负整数且满足 $ A_1+B_1\ =\ A_2+B_2\ =\ \dots\ =\ A_N+B_N $，则输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
4
2 0 -1 3
3 -1 4 2
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
3
1 2 3
1 2 4
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
3
1 2 -1
1 2 4
```

### 样例输出 #3

```text
No
```

## 提示

### 约束条件

- $ 2\ \leq\ N\ \leq\ 2000 $
- $ -1\ \leq\ A_i\ \leq\ 10^9 $
- $ -1\ \leq\ B_i\ \leq\ 10^9 $
- 输入中的所有值均为整数

### 样例解释 1

按以下步骤操作：
- 将 $ A_3 $ 替换为 $ 1 $；
- 将 $ B_2 $ 替换为 $ 1 $；
- 将 $ A $ 重新排列为 $ (1,3,0,2) $。

操作后得到 $ A\ =\ (1,3,0,2) $ 和 $ B\ =\ (3,1,4,2) $，所有元素均为非负整数且 $ A_1+B_1\ =\ A_2+B_2\ =\ A_3+B_3\ =\ A_4+B_4\ =\ 4 $。

### 样例解释 2

无论进行何种操作，都无法使 $ A_1+B_1\ =\ A_2+B_2\ =\ A_3+B_3 $ 成立。

翻译由 DeepSeek R1 完成

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc195_b [ARC195B] Uniform Sum

- 作者：2huk（UID 748509）
- 发布时间：2025-03-25 17:31
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/5ch2jpva

令 $f(z)$ 表示最多能找到多少个对 $(i, j)$ 使得 $a_i + b_j = z$，且每个对的 $i$ 互不相同，$j$ 互不相同。比如当 $a=[1,1],b=[2,2]$ 时 $f(3)=2$。

令数组 $a$ 中 $-1$ 的个数为 $c_a$，数组 $b$ 中 $-1$ 的个数为 $c_b$。

如果最终我们希望 $a_1+b_1=a_2+b_2=\dots=z$，首先我们会尽可能多地将已经确定的数字（不是 $-1$ 的数字）配对，这样总共会配成 $f(z)$ 个对。

此时数组 $a$ 中还剩于有 $c_a$ 个 $-1$ 和 $n-c_a-f(z)$ 个非 $-1$，数组 $b$ 中有 $c_b$ 个 $-1$ 和 $n-c_b-f(z)$ 个非 $-1$。现在这些非 $-1$ 的数已经没法两两配对了（因为上一步匹配完了），因此每个非 $-1$ 的数都会找一个 $-1$ 进行配对。于是 $z$ 合法等价于 $c_a \ge n-c_b-f(z)$ 且 $c_b \ge n-c_a-f(z)$。

当然，因为 $-1$ 不能替换为负数，所以 $z \ge \max(a_1,a_2,\dots,a_n,b_1,b_2,\dots,b_n)$ 是必要的。

首先特判掉一个特殊情况：如果 $c_a \ge n -c_b$ 且 $c_b \ge n-c_a$（即 $f(z) =0$），那么直接输出 Yes。这个的含义是，每个非 $-1$ 的数都能找到一个 $-1$ 配对。显然这样是可以构造的，把 $z$ 取到非常大即可。

现在我们只需要求解所有 $f(z),0 \le z \le 2\times 10^9$ 就好了。全求出来显然不可能，但显然满足 $f(z) \ne 0$ 的 $z$ 是 $n^2$ 级别的。这样复杂度就对了。

但是怎样快速的求出这 $n^2$ 个 $f(z)$ 的值呢？首先将 $a,b$ 放到桶里，令 $A_x$ 表示 $a$ 中 $x$ 的出现次数，$B_x$ 表示 $b$ 中 $x$ 的出现次数，$n^2$ 枚举 $i,j$，将 $f(i+j)$ 加上 $\min(A_i,B_j)$ 即可。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 2010;

int n, a[N], b[N];
unordered_map<int, int> A, B, f;

signed main() {
    cin >> n;

    int mx = 0;
    for (int i = 1; i <= n; ++ i ) {
        cin >> a[i];
        A[a[i]] ++ ;
        mx = max(mx, a[i]);
    }
    
    for (int i = 1; i <= n; ++ i ) {
        cin >> b[i];
        B[b[i]] ++ ;
        mx = max(mx, b[i]);
    }
    
    for (auto [i, x] : A)
        if (i != -1)
            for (auto [j, y] : B)
                if (j != -1)
                    f[i + j] += min(x, y);

    if (A[-1] >= n - B[-1]) {
        cout << "Yes\n";
        return 0;
    }

    for (auto [i, x] : f)
        if (i >= mx && A[-1] >= n - B[-1] - x) {
            cout << "Yes\n";
            return 0;
        }

    cout << "No\n";
    
    return 0;
}
```

---

### 题解 2：这就是平衡树的常数吗？爱了爱了

- 作者：xie_T34（UID 846661）
- 发布时间：2025-03-25 09:32
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/rv8ebsow

## 题意

给你两个长度为 $n$ 的数列 $A,B$，你可以以任意顺序使用以下任意操作任意次：

1. 若 $A_i=-1$，将 $A_i$ 替换为任意非负整数。
2. 若 $B_i=-1$，将 $B_i$ 替换为任意非负整数。
3. 以任意顺序重新排列 $B$。

如果能够在多次操作后使得对于每一个 $1\le i,j\le n$ 都有 $A_i+B_i=A_j+B_j$，且所有的元素都是非负的，输出 `Yes`，否则输出 `No`。

$1\le n\le 2000,-1\le A_i,B_i\le 10^9$。

注意这题时限是 $5$ 秒。

## 思路

首先可以知道的是 $-1$ 可以修改为任意数，所以所有的 $-1$ 和其它数匹配成一对之后，这些数对的和都可以是相等的，我们就不用去考虑匹配 $-1$ 的数对了，那么当两个数列 $-1$ 的总数 $\ge n$ 时，每一个数都可以匹配上一个 $-1$，答案直接就是 `Yes`。

设 $-1$ 的数量为 $x$，我们就应该去找出 $n-x$ 个和相等的数对，而且数对的和**必须大于等于两个数列的最大值**，因为修改 $-1$ 出来的数是非负的。注意到 $n\le 2000$，那么我们直接 $O(n^2)$ 暴力枚举所有可能的和即可，随后把这些可能的和加到一个桶里面，然后遍历这个桶找出符合条件的和，找得到就是 `Yes`，找不到就是 `No`。

理想很美好现实很骨感，因为 $n^2$ 的数量达到了惊人的 $4\times 10^6$，然后题目里面单个元素的数值又给你顶到了 $10^9$，哇这不就是让你老老实实去用 `map` 吗？然后你还发现 $5$ 秒时限以为这把稳了，结果平衡树超大常数直接发力让你的程序直接超时到飞起来。

嗯所以我们还是老老实实使用我们的 `unordered_map` 吧，哈希表可比平衡树快多了，当然我使用了神秘力量 `gp_hash_table` 求稳。

孩子们这件事告诉我们在不卡哈希 `unordered_map` 的题目底下平衡树 `map` 就是一坨。千万不要滥用 `map` 不然程序当场坠机给你看。

`gp_hash_table` 和 `map` 系列的用法是一样的，操作直接套就行了。最后 $300$ 毫秒光速飞过。AC 完了一看哎呀哈希表得了 MVP，平衡树就是 town in go。

## 代码


```cpp
#include<bits/extc++.h>
#include<bits/stdc++.h>
#define ll long long
using namespace std;
using namespace __gnu_pbds;
//...省略快读快写
int n,a[2005],b[2005],x,y,mx;
gp_hash_table<int,int>A,B,C;
int main(){
	n=read();
	for(int i=1;i<=n;i++)a[i]=read();
	for(int i=1;i<=n;i++)b[i]=read();
	for(int i=1;i<=n;i++){
		x+=(a[i]==-1);
		y+=(b[i]==-1);
		mx=max({mx,a[i],b[i]});
	}
	if(x+y>=n){puts("Yes");return 0;}
	for(int i=1;i<=n;i++){
		if(~a[i])A[a[i]]++;
		if(~b[i])B[b[i]]++;
	}
	for(auto i=A.begin();i!=A.end();i++){
		for(auto j=B.begin();j!=B.end();j++){
			int vala=i->first;
			int valb=j->first;
			int cnta=i->second;
			int cntb=j->second;
			C[vala+valb]+=min(cnta,cntb);
		}
	}
	for(auto it=C.begin();it!=C.end();it++){
		int val=it->first;
		int num=it->second;
		if(val>=mx&&num>=n-x-y){
			puts("Yes");return 0;
		}
	}
	puts("No");
	return 0;
}
```

---

### 题解 3：Solution Of AT_arc195_b [ARC195B] Uniform Sum

- 作者：Dr1fty（UID 729358）
- 发布时间：2025-05-02 22:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/51ldw2g3

### Solution

设最后我们做出来的配对是 $A_x + B_y = \cdots = k$。设最终的答案为 $f(k)$。

首先考虑什么时候一定有解。

我们观察得到，当 $-1$ 的个数大于等于 $n - 1$ 时一定有解，这启发我们关注 $-1$ 的个数。

事实上，$-1$ 的个数意味着我们所需要配对多少对使得它们的和相同。即，$n$ 减 $-1$ 的个数要不大于 $f(k)$。这是必要的。

由于只能是非负整数。那么还有一个必要条件是 $k$ 大于 $A, B$ 中的最大值。

这两个必要条件合在一起是充要的。

我们有 $f(k) = \sum_{x + y = k} \min \{\mathrm{cntA}_x, \mathrm{cntB}_y\}$。

因此可以根据这个式子开 map 记录 $A, B$ 和答案。

最后遍历 map 判断是否存在这样一个充要的 $k$ 就可以了。

不懂为什么有人说 map 过不去。

### Code


```cpp
#include <iostream>
#include <map>

using namespace std;
int n, cnt, x, mx;
map <int, int> A, B, mp;

int main() {
	cin.tie(nullptr) -> sync_with_stdio(false);
	cin >> n;
	for (int i = 1; i <= n; i ++) {
		cin >> x;
		mx = max(mx, x);
		if (x == -1) cnt ++;
		else A[x] ++; 
	}
	for (int i = 1; i <= n; i ++) {
		cin >> x;
		mx = max(mx, x);
		if (x == -1) cnt ++;
		else B[x] ++;
	}
	if (cnt >= n - 1) return cout << "Yes\n", 0;
	for (auto [i, x] : A) 
	for (auto [j, y] : B) {
		mp[i + j] += min(x, y);
	}
	for (auto [p, q] : mp) {
		if (q >= n - cnt && p >= mx) 
			return cout << "Yes\n", 0;
	}
	cout << "No\n";
	return 0;
}
```

---

### 题解 4：题解：AT_arc195_b [ARC195B] Uniform Sum

- 作者：niu_zh（UID 731149）
- 发布时间：2025-04-18 12:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0d0mhw8k

#### 思路

显然，最终的和肯定大于等于最大值。

此时一个有 $-1$ 的数对可以变成任意数。

只用考虑没法有 $-1$ 的数对。

考虑用桶存储数对和为某值时不用 $-1$ 的数对。当此值大于等于 $n$ 减 $-1$ 的个数就有解。

#### 代码

```cpp
/*
 * @FilePath: test.cpp
 * @Author: niu-zh
 */
#include <bits/stdc++.h>
using namespace std;
const int N=2000+10;
int a[N],b[N];
map<int,int> ma,mb,mp;
int main()
{
	int n,cnt=0,maxx=0;
	cin>>n;
	for (int i=1; i<=n; i++)
	{
		cin>>a[i];
		if (a[i]==-1)
		{
			cnt++;
		}
		else
		{
			maxx=max(maxx,a[i]);
			ma[a[i]]++;
		}
	}
	for (int i=1; i<=n; i++)
	{
		cin>>b[i];
		if (b[i]==-1)
		{
			cnt++;
		}
		else
		{
			maxx=max(maxx,b[i]);
			mb[b[i]]++;
		}
	}
	for(auto i:ma)
	{
		for (auto j:mb)
		{
			mp[i.first+j.first]+=min(i.second,j.second);
		}
	}
	if (cnt>=n)
	{
		cout<<"Yes";
		return 0;
	}
	for (auto x:mp)
	{
		if (x.first>=maxx&&x.second>=n-cnt)
		{
			cout<<"Yes";
			return 0;
		}
	}
	cout<<"No";
	return 0;
}
```

---

### 题解 5：题解：AT_arc195_b [ARC195B] Uniform Sum

- 作者：CatnipQwQ（UID 1632451）
- 发布时间：2025-03-26 07:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7hzj9hhk

首先，如果一个 $A$ 中的不是 $-1$ 的数和 $B$ 中的不是 $-1$ 的数配对了，那么所有这样的对的和是要相等的。并且如果两者中存在至少一个 $-1$，那么它们的和可以被修改成与其它配对的和相等的形式，所以我们不管它。并且不难得出 $-1$ 是会尽量与不是 $-1$ 的数配对。假设两个序列中总共有 $cnt$ 个 $-1$，那么问题就变成了我们需要找出 $n-cnt$ 对数使得它们的和相等。在一开始想这题的时候我想的是 DP，发现复杂度怎么也不能低于 $O(n^3)$。但其实我们可以枚举这样的配对并把它的和存进桶里，如果桶里有一个数出现了超过 $n-cnt$ 次就有解。不过这样的算法会 WA 掉。问题在于当 $A,B$ 中有重复的元素时会算重。于是我们修改一下这个算法，枚举 $A$ 中的值 $va$ 和 $B$ 中的值 $vb$。假设它们分别在对应的序列里出现了 $ca,cb$ 次，那么在桶中 $va+vb$ 的位置加上 $\min(ca,cb)$。于是这题就做完啦 awa。

两个需要注意的地方：
+ 由于 $-1$ 不能变成一个负数，所以桶中的值还需要满足它不小于两个序列的最大值。
+ 注意特判如果 $cnt\geq n$，直接输出 `Yes`。

Code：
```cpp
#include <bits/stdc++.h>
using namespace std;
int a[2005], b[2005];
int aval[2005], acnt[2005], bval[2005], bcnt[2005];
int main()
{
	map<int,int> ba, bb;
	int n, cnt=0, maxx=0;
	scanf("%d", &n);
	for(int i=1; i<=n; i++)
	{
		scanf("%d", &a[i]);
		if(a[i]==-1)
			cnt++;
		else
		{
			maxx=max(maxx, a[i]);
			ba[a[i]]++;
		}
	}
	for(int i=1; i<=n; i++)
	{
		scanf("%d", &b[i]);
		if(b[i]==-1)
			cnt++;
		else
		{
			maxx=max(maxx, b[i]);
			bb[b[i]]++;
		}
	}
	int tota=0, totb=0;
	for(auto val:ba)
	{
		aval[++tota]=val.first;
		acnt[tota]=val.second;
	}
	for(auto val:bb)
	{
		bval[++totb]=val.first;
		bcnt[totb]=val.second;
	}
	map<int,int> tong;
	for(int i=1; i<=tota; i++)
	for(int j=1; j<=totb; j++)
		tong[aval[i]+bval[j]]+=min(acnt[i], bcnt[j]);
	if(cnt>=n)
	{
		printf("Yes\n");
		return 0;
	}
	for(auto val:tong)
	{
		if(val.first>=maxx&&val.second>=n-cnt)
		{
			printf("Yes\n");
			return 0;
		}
	}
	printf("No\n");
	return 0;
}
```

---

### 题解 6：题解：AT_arc195_b [ARC195B] Uniform Sum

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2025-03-25 19:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8g6tvpuj

一发罚时，怎么说？

结论题。

考虑 $a_i+b_i$ 能否为 $x$。则要满足：

- $\max(\max_{i=1}^n a_i,\max_{i=1}^n b_i)\le x$。否则，定有数为负。
- 设 $a,b$ 共有 $s$ 个 $-1$，且 通过重排有存在 $k$ 组 $(i,j)$，所有 $i,j$ 互不相等且 $a_i+b_j = x$，则 $s+k \ge n$。具体的，排列方式为每个 $a_i$ 排至第 $j$ 个位置，剩余位置通过重拍保证 $a_i = -1$ 或 $b_i=-1$。

首先计算 $s$。接着考虑如何计算 $k$。

定义 $s1_i$ 为 $a$ 中值为 $i$ 的数的个数，$s2_i$ 为 $b$ 中值为 $i$ 的数的个数。$k=\sum_{i=0}^{x} a_i+b_{x-i}$。

对于 $x=a$ 时 $k$ 为 $ans_a$，则：

将 $a,b$ 排序后，枚举 $i,j$，使 $a_i,b_j \ne -1$ 且 $a$ 中没有枚举到 $a_i$，$b$ 中没有枚举到 $b_j$，将 $ans_{a_i+b_j}$ 加上 $s1_{a_i}+s2_{b_j}$。若 $ans_{a_i+b_j}\ge n-s$，有解。

---

