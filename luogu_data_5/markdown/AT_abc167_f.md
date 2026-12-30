# AT_abc167_f [ABC167F] Bracket Sequencing

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc167_f

## 题目描述

我们将满足以下任一条件的字符串定义为**括号序列**。

1. 空字符串。
2. 存在某个括号序列 $A$，将 `(`、$A$、`)` 按此顺序连接得到的字符串。
3. 存在某两个非空括号序列 $A$、$B$，将 $A$、$B$ 按此顺序连接得到的字符串。

给定 $N$ 个字符串 $S_i$。你可以以任意顺序连接所有 $S_i$，问是否可以构成一个括号序列。

## 输入格式

输入以以下格式从标准输入读入。

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

如果可以以任意顺序连接 $S_i$ 使其构成括号序列，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
2
)
(()
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
2
)(
()
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
4
((()))
((((((
))))))
()()()
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
3
(((
)
)
```

### 样例输出 #4

```text
No
```

## 提示

## 限制

- $1 \leq N \leq 10^6$
- 所有 $S_i$ 的总长度不超过 $10^6$
- $S_i$ 仅由 `(` 和 `)` 组成，且为非空字符串

## 样例解释 1

按 `(()`、`)` 的顺序连接可以得到一个括号序列。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_abc167_f [ABC167F] Bracket Sequencing

- 作者：#SUSPENDED#（UID 1435840）
- 发布时间：2025-08-23 17:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/g5jgfz9w

## 题解：[AT_abc167_f [ABC167F] Bracket Sequen](https://www.luogu.com.cn/problem/AT_abc167_f)



### 思路

#### 1. 预处理

我们先分析一下每个字符串，字符串只有 `(` 和 `)`，所以只要有一个 `)` 与他前面的一个 `(` 匹配，那他就不会对这个字符串是否是括号序列造成影响。

既然这样，那还管他干嘛，直接删掉就行了，反正都一样。

思考一下，把每一对匹配的都删掉之后，这个字符串变成了什么？

显然，对于一个 `(`，若它的右边有一个 `)`，那他们就匹配了，然后被删去。如果这个 `(` 没有被删去，说明它的右边没有 `)`，然后就在字符串的右边堆了一些 `(`（可能有多个，可能只有 $1$ 个，也可能一个都没有）。同理，字符串的左边也有一些 `)`。

所以，每个字符串删完之后，大概是这个样子：

$$\text{)}\cdots \text{)(}\cdots\text{(}$$

不难发现，每个字符串只需要两个数就可以表示。这里使用 $l$ 表示这个字符串中的右边**有多少个左括号**，$r$ 表示左边**有多少个右括号**。

接下来考虑如何得到 $l$ 和 $r$，可以发现，只要遍历一遍：
- 遍历到 `(`，那么 $l \gets l+1$。
- 遍历到 `)`，那么判断 $l$ 是否等于 $0$。
  - 如果是，那么 $r \gets r+1$；
  - 如果不是，那么这个 `)` 就可以和前面的一个 `(` 匹配，都删掉，也就是 $r \gets r-1$。

#### 2. 贪心
接下来就到了最难的部分了——用什么顺序把字符串拼起来，也就是贪心的策略。

因为括号匹配要先有 `(` 再有 `)`，我们检查括号是否匹配时要先减去这个字符串左边的 `)` 的数量，也就是 $r$，然后再加上右边的 `(` 的数量，当它小于 $0$ 时，就有括号无法匹配，所以要使它最小值最大。

- 当一个字符串的 $l$ 大于 $r$，另一个 $l$ 小于等于 $r$ 时，把第一个放在前面。
  :::info[举例]
  - 小于
    ```
    ))(((
    ))))((
    ```
    这时先取第一个最小值为 $-3$，先取第二个最小值为 $-4$，所以把第一个放在前面。
    
  - 等于
     ```
    (((
    ))((
    ```
     这时先取第一个最小值为 $1$，先取第二个最小值为 $-2$，所以把第一个放在前面。
    :::
- 当一个字符串的 $l$ 小于等于 $r$，另一个 $l$ 大于 $r$ 时，把第一个放在后面。
  
    其实就是上一种倒过来。
  :::info[举例]
  - 小于
    ```
    ))))((
    ))(((
    ```
     这时先取第一个最小值为 $-5$，先取第二个最小值为 $-3$，所以把第一个放在后面。
    
   - 等于
      ```
      ))((
      (((
      ```
      这时先取第一个最小值为 $-2$，先取第二个最小值为 $1$，所以把第一个放在后面。
 
     :::
- 当两个字符串的 $l$ 都大于 $r$ 时，按 $r$ 升序排序。
   :::info[举例]{open}
  ```
  )))((((
  ))(((
  ```
  这时先取第一个最小值为 $-r_1$，先取第二个最小值为 $-r_2$，显然 $r$ 小应在前面，所以按 $r$ 升序排序。
  :::  
- 当两个字符串的 $l$ 都小于 $r$ 时，按 $l$ 降序排序。
  :::info[举例]{open}
  ```
  )))((
  ))(
  ```
  这时先取第一个最小值为 $-r_1+l_1-r_2$，先取第二个最小值为 $-r_2+l_2-r_1$，显然 $l$ 小应在后面，所以按 $l$ 降序排序。
  :::

#### 3. 检查

排好序之后，检查一下，如果还是不匹配那么输出 `No`，否则输出 `Yes`，[P1739](https://www.luogu.com.cn/problem/P1739) 都会吧。

---
[AC 记录](https://atcoder.jp/contests/abc167/submissions/68818297)。\
[双倍经验](https://www.luogu.com.cn/problem/P9446)。

code: 
```cpp
#include <bits/stdc++.h>
using namespace std;

inline int read() {
	int x=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=(x<<1)+(x<<3)+(ch^48);ch=getchar();}
	return x*f;
}

const int N = 5e6 + 5;

int n;
struct Str
{
    int num;
    int l, r;
} str[N];

bool cmp(Str x, Str y)
{
    if (x.l > x.r && y.l <= y.r)
        return 1;
    if (x.l <= x.r && y.l > y.r)
        return 0;
    if (x.l > x.r && y.l > y.r)
        return x.r < y.r;
    else
        return x.l > y.l;
}

int main()
{
    n = read();
    for (int i = 1; i <= n; i++)
    {
        string s;
        cin >> s;
        int len = s.size();
        str[i].num = i;
        for (int j = 0; j < len; j++)
            if (s[j] == '(')
                str[i].l++;
            else if (str[i].l > 0)
                str[i].l--;
            else
                str[i].r++;
    }

    sort(str + 1, str + n + 1, cmp);
    int sum = 0;
    for (int i = 1; i <= n; i++)
    {
        sum -= str[i].r;
        if (sum < 0)
        {
            puts("No");
            return 0;
        }
        sum += str[i].l;
    }
    
    if (sum)
        puts("No");
    else
        puts("Yes");

    return 0;
}

// By Liuyuhan1522
```
我的第一篇蓝题题解。求通过。

---

### 题解 2：ABC167F题解

- 作者：IsaacX（UID 631576）
- 发布时间：2023-05-26 19:03
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/s91gbsgm

# [Bracket Sequencing](https://www.luogu.com.cn/problem/AT_abc167_f)
学校模拟赛出了的一道贪心题。
## 思路
考虑如何将这 $n$ 个字符串排序，因为每个字符串里已经匹配的括号无法对整个的答案造成影响，所以可以把每个字符串中**已经匹配**的括号删掉，化简到 $\texttt{))))((((}$ 的形式，也就是左边全是 $\texttt{)}$ 右边全是 $\texttt{(}$。

考虑贪心，由于最左边有剩余的左括号，我们每放一个存在剩右括号的字符串，都会消耗一部分左括号，我们肯定是让消耗少的优先放前面。（每次都会补充多余消耗的左括号，所以左括号会一直变大，而每次选择消耗最少的，显然更优。）

把左边的安排完后，右边同理：一定是优先让消耗右括号少的放在右边。

综上：对于每个字符串剩下 $a$ 个左括号，剩下 $b$ 个右括号。

如果 $a\ge b$ 其放到左边，否则，都放在右边。

- 对于左边的字符串，$b$ 越小，越往左边。
- 对于右边的字符串，$a$ 越小，越在右边。

最后，把按顺序排好的字符串连起来，检查它是不是一个合法的括号序列即可。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n,tot1,tot2;
string ans;
struct str
{
    string s;
    int l,r;
}a[1000005],b[1000005];
str get_new(string s)//预处理每个字符串
{
    int len=s.size(),cnt1=0,cnt2=0;
    stack<char>stk;
    for(int i=0;i<len;i++)
    {
        if(s[i]==')'&&!stk.empty()&&stk.top()=='(')
            stk.pop();
        else
            stk.push(s[i]);
    }
    string ret="";
    for(int i=stk.size()-1;i>=0;i--)
    {
        char tp=stk.top();
        ret+=tp;
        if(tp=='(')
            cnt1++;//左括号的数量
        else
            cnt2++;//右括号的数量
        stk.pop();
    }
    reverse(ret.begin(),ret.end());//因为是倒序从栈里取出来的，所以最后要翻转
    return {ret,cnt1,cnt2};
}
bool cmp1(str x,str y)
{
    return x.r<y.r;
}
bool cmp2(str x,str y)
{
    return x.l>y.l;
}
bool check()//判断是不是合法括号序列
{
    int len=ans.size();
    stack<char>stk;
    for(int i=0;i<len;i++)
    {
        if(ans[i]==')')
        {
            if(stk.empty()||stk.top()==')')
                return 0;
            else
                stk.pop();
        }
        else
            stk.push('(');
    }
    return stk.empty();
}
int main()
{
    scanf("%d",&n);
    for(int i=1;i<=n;i++)
    {
        string s;
        cin >> s;
        str tmp=get_new(s);
        if(tmp.s=="")
            continue;
        if(tmp.l>=tmp.r)
            a[++tot1]=tmp;//放在左边
        else
            b[++tot2]=tmp;//放在右边
    }
    sort(a+1,a+tot1+1,cmp1);//按b的值排序
    sort(b+1,b+tot2+1,cmp2);//按a的值排序
    for(int i=1;i<=tot1;i++)
    {
        ans+=a[i].s;
    }
    for(int i=1;i<=tot2;i++)
    {
        ans+=b[i].s;//把左右连起来
    }
    if(check())
        printf("Yes");
    else
        printf("No");
}

```
希望本篇题解能帮到大家！！！

---

### 题解 3：题解：AT_abc167_f [ABC167F] Bracket Sequencing

- 作者：Orange714（UID 1055731）
- 发布时间：2025-07-14 20:55
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/r0xi2vl0

教练把这道题放在数据结构优化动态规划的题单里，全队都是贪心做的......  
挺有含金量的一道贪心
## 这篇题解，绝对用大白话给你讲清楚！

## Part 1 分析单个字符串

对于每个单独的子字符串，如果里面有已经合法了的一对括号，那我们还考虑它干嘛，把这一对括号删了不就行了，反正管不管它们都一样。

那我们删完这些合法括号对之后，剩下的括号会是什么样？

显然，对于一个`(`，假如它的右边有一个`)`，那它们构成了合法括号对，理应被删去。但是这个`(`没有被删，说明它的右边没有`)`，那么许多个`(`的处境都像这样，在子序列的右边就有许多`(`。而对于每一个`)`，它的左边也没有`(`，所以子字符串的左边堆积了很多`)`。

那么这个删去合法括号对后的子字符串应该长这样：

$)\ )\ )\ )\ \dots\ )\ )\ (\ (\ \dots\ (\ (\ (\ ($

很明显，想要表达这个字符串，只需要两个数字就行。$l$ 代表这个子字符串的右边部分有多少个左括号`(`，$r$ 代表这个子字符串的左边部分有多少个右括号`)`。

那怎么得到 $l,r$？我们可以遍历一遍这个子字符串，如果遇到了一个`(`，那就把 $l$ 加一。如果遇到了一个`)`，判断这时候 $l$ 是否等于零，如果不为零，说明这个遇到的`)`可以和前面的某个`(`~~牵手成功~~匹配，于是把 $l$ 减一。但如果 $l$ 为零，那么这个`)`的左边没有`(`，无法匹配成合法括号对，把 $r$ 加一。

代码实现如下：
```cpp
constexpr int N =5e6 + 5;
int n;
string s;
struct Node {
	int l, r;
} node[N];

/...

    cin >> n;
	for (int i = 1; i <= n; ++ i) {
		cin >> s;
		for (int j = 0; j < s.size(); ++ j) {
			if (s[j] == '(') node[i].l ++;
			else {
				if (node[i].l > 0) node[i].l --;
				else node[i].r ++;
			}
		}
	}
```

## Part 2 考虑答案获取方式

接下来需要考虑如何在子字符串与子字符串之间匹配括号。

众所周知，一个`(`和一个`)`才能组成一对括号。（废话）  
对于一个子字符串 $node[i]$，把它给放进已经准备好了的期望序列中，我们首先需要 $node[i].r$ 个`(`与 $node[i]$ 中的`)`匹配，然后期望序列中会再插入 $node[i].l$ 个`(`·。

这里的关键就是原期望序列中存不存在 $node[i].r$ 个`(`来用于匹配，如果不够，那就不能组成最终的合法括号序列。

设 $tmp$ 表示当前的期望序列中有多少个还空闲，也就是还没配对的`(`，每次往后面接入子字符串 $node[i]$，先减去 $node[i].r$ 用于匹配，再补充上 $node[i].l$ 个`(`，如果此时减完后 $tmp < 0$，说明`(`不够，那么无法得到最终合法序列，输出`No`。如果到接入最终的子字符串后，$tmp$ 始终不为负，说明得到了答案，输出`Yes`。

这一段的代码实现：
```cpp
        tmp -= node[i].r;
		if (tmp < 0) {
			cout << "No\n";
			return 0;
		}
		tmp += node[i].l;
```
（循环 $n$ 次）

## Part 3 贪心策略规划

分析到这里，发现这道题最难的地方就是排序了。按什么顺序来接入子字符串是最优的？

对于一个子字符串 $node[i]$，当我们处理完它之后，$tmp$ 变大了 $node[i].l - node[i].r$（这个数可能为负），显然，我们肯定希望 $tmp$ 变得更大以承受后面的 $node[j].r$，所以应该尽可能先接入 $node[i].l - node[i].r \ge 0$ 的子字符串。

所以，在计算完每个子字符串的 $l$ 和 $r$ 之后，我们应该先进行分类，$l - r \ge 0$ 的 放在数组 $mr[\ ]$ 里面，$l - r < 0$ 的放在数组 $ls[\ ]$ 里面。

这一段的代码实现：
```cpp
	    if (node[i].l >= node[i].r) mr[++ totmr] = node[i];
		else ls[++ totls] = node[i];
```

先对于 $mr[\ ]$ 进行考虑，首先 $tmp$ 初始化为零，对于一个 $mr[\ ]$ 中的子字符串，首先需要使 $mr[i].r \le tmp$ 才能接入，其次我们肯定需要使 $mr[i].l$ 尽可能大。但我们发现对于使 $mr[i].l$ 尽可能大的考虑是不必要的，为什么呢？因为假如这里有 $mr[i],mr[j],mr[k]$，它们的 $r$ 都小于等于 $tmp$ ，因为它们的 $l$ 都大于 $r$，我们在考虑接入其中一个（比如$mr[i]$）之后，$tmp$ 肯定是在 $- mr[i].r$ 再 $+mr[i].l$ 之后变大了的。那么 $tmp$ 依然比 $mr[j].r$ 和 $me[k].r$ 大，所以先接入哪个无所谓，只需要 $r < tmp$ 就够了。

所以，对于 $mr[\ ]$ 部分，我们以 $r$ 为关键字升序排序肯定是最优的。

那对于 $ls[\ ]$ 部分又该怎么办？不需要再类似前面那样分析了，我们换一个角度思考问题：  
如果我换一种做法，设 $tmp'$ 表示当前右边还剩多少个未配对的`)`，每次对于子字符串 $node[i]$，先减去 $node[i].l$ 再加上 $node[i].r$，保证中间 $tmp'$ 一直不为负，那么结论和前面 $mr[\ ]$ 的是恰好对称的，我们肯定希望 $l$ 小的节点先被接入，于是我们会把 $l$ 小的放在右边，等价于把 $l$ 大的放左边。

于是我们得到结论，对于 $ls[\ ]$ 部分，以 $l$ 为关键字降序排列一定是最优的。

至此，排序完毕，已经得到最优的期望序列，遍历一遍检查 $tmp$ 就行了。

## Part 4 Code

```cpp
#include <iostream>
#include <cstring>
#include <algorithm>
#define int long long

using namespace std;

constexpr int N =5e6 + 5;
int n;
string s;
struct Node {
	int l, r;
} node[N], mr[N], ls[N];
int totmr, totls;
inline bool cmpmr (Node x, Node y) {
	return x.r < y.r;
}
inline bool cmpls (Node x, Node y) {
	return x.l > y.l;
}

signed main () {
	cin >> n;
	for (int i = 1; i <= n; ++ i) {
		cin >> s;
		for (int j = 0; j < s.size(); ++ j) {
			if (s[j] == '(') node[i].l ++;
			else {
				if (node[i].l > 0) node[i].l --;
				else node[i].r ++;
			}
		}
		if (node[i].l >= node[i].r) mr[++ totmr] = node[i];
		else ls[++ totls] = node[i];
	}
	sort(mr + 1, mr + totmr + 1, cmpmr);
	sort(ls + 1, ls + totls + 1, cmpls);
	int tmp = 0;
	for (int i = 1; i <= totmr; ++ i) {
		tmp -= mr[i].r;
		if (tmp < 0) {
			cout << "No\n";
			return 0;
		}
		tmp += mr[i].l;
	}
	for (int i = 1; i <= totls; ++ i) {
		tmp -= ls[i].r;
		if (tmp < 0) {
			cout << "No";
			return 0;
		}
		tmp += ls[i].l;
	}
	
	if (tmp) cout << "No";
	else cout << "Yes";
	return 0;
}
```

懂了没，快点赞！

（求管理员大大通过）

---

### 题解 4：题解：AT_abc167_f [ABC167F] Bracket Sequencing

- 作者：Ebola（UID 20158）
- 发布时间：2025-10-08 09:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/7b277nmk

首先可以把所有括号序列内部匹配，剩下 `)))...(((` 的形式。

考虑括号序列的图形含义，把 `)` 认为是向右下走一步，`(` 认为是向右上走一步。这样剩下的括号序列就是一些 V 型路径（先降 $A$ 格，再升 $B$ 格）。要把这些路径拼成一个山，且不能越过底边。

![](https://cdn.luogu.com.cn/upload/image_hosting/oc75qxaw.png)

把路径分为两类：用完后上升的 $(A\leq B)$、用完后下降的 $(A>B)$。先用第一类到达山顶，再用第二类回到山脚。

考虑构造山顶左边的部分：显然可以按 $A$ 从小到大排序，因为任何时候只要能用 $A$ 较大的，则必然能用 $A$ 较小的。

山顶右边的部分可以镜像对称一下，然后用左边的做法去做。

---

### 题解 5：题解 AT_abc167_f 【Bracket Sequencing】

- 作者：Presentation_Emitter（UID 224991）
- 发布时间：2022-11-21 22:00
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vc8xidst

草这题不是那个 ICPC WF 的阳光普照 H 题吗，不过这种题撞了也比较正常。

考虑删掉原括号序列中的所有匹配的括号对，之后每个括号序列就都形如 `)))...))((...(((` 的形式，即前半部分全为右括号，后半部分全为左括号。某个部分可能为空，即全为左括号或全为右括号。记右括号数量为 $r$，左括号数量为 $l$。

考虑构造一个合法的方案。发现括号序列共有两种：

- $r \le l$。

按 $r$ 从小到大放置。$r$ 个右括号相当于要求放置前的数列的左括号数量 $-$ 右括号数量 $\ge r$，不难发现这个差值是单调不减的，于是这个贪心是正确的。

- $r \gt l$。

考虑将串翻转，发现本质上与上面的情况相同，于是按 $l$ 从大到小放置即可。

---

### 题解 6：ICPCH

- 作者：Danno0v0（UID 167279）
- 发布时间：2022-11-12 12:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hv9g1nzz

~~打 Pokemmo 时发现过不去对面的剩饭吉利蛋陷入了沉思。于是结合吉利蛋的疯狂生蛋突然发现好像可以这么做。~~

对于一个串，将左括号记为 +1，右括号记为 -1，于是我们便可以处理出两个东西：

- `lowest`:该串所有前缀和其中的最小值。

- `all`:该串总和。

于是我们发现假设我们当前的总和为 `p`，那么我们要保证 `p` $+$ `lowest` $\geqslant 0$ ，在加入这个串后 `p` $\rightarrow$ `all` $+$ `p`。

好极了，现在来考虑顺序吧。

把串分成四类分开考虑。

- `lowest` $\geqslant 0$，`all`$\geqslant 0$ 

显然随便加，而且一开始就加进去。让 `p` 尽可能大。

- `lowest` $\geqslant 0$，`all`$< 0$

显然不可能出现。

- `lowest` $<0$，`all` $\geqslant$ $0$

有点意思了。

对于这样一个串，我们可以知道，当我们试图加入这样一个串时，只要成功加入，`p` 就不降。

也就是说，我们只需要尽可能加入能加入的串就好了。

具体做法按照 `lowest` 从大到小排个序就好了。

- `lowest` $<0$，`all` $<0$ 

开始快乐了。很明显最后再来加这一类。

怎么办呢。

加入，我们遵从着：

> 只要成功加入， `p` 就一定会下降；既然如此，就应该让 `lowest` 小的串先加入，这样才能保证能加进去。

于是我们来一组 hack：

```
(p=9)
string1:lowest=-8 all=-4
string2:lowest=-6 all=-1
```

那么换一种：

> 要让 `p` 尽可能慢速地下降，于是应该先让 `all` 小的串先假如。

于是又来一组 hack：

```
(p=8)
string1:lowest=-8 all=-2
string2:lowest=-6 all=-1
```

好！（赞赏）

于是应该怎么排序呢。

这个时候我们充分发挥想象力，看看倒着会怎么样。

比方说：

```
string:lowest=-8,all=-3
```

假如在某个时刻我们捡起了这个串，那么捡起后我们的 `p` 一定大于等于 $5$ 。

倒着看，也就是我们要让 `p` 大于等于 $(8-3)=5$ 我们才能加入这个串。

于是所有的此类串倒着看都可以处理成诸如“`p` 大于某个数时，给 `p` 加上某个数”。

我们给定一个初始值，经过这些操作，就会得到终值。

将反过来看的操作反过来，就变成终值经过操作变成初始值。

意味着只需要终值小于等于 `p` 那么 `p` 就可以经过全部这些操作了！

意味着只需要终值尽可能小就可以了。

意味着，我们按照 `all` $-$ `lowest` 的大小从小到大，这样终值就会最小了！

由于这是反的，意味着实际加入时的顺序是按 `all` $-$ `lowest` 从大到小的顺序加入的。

那么这一类的顺序也就确定了。

然后就没了。

code:

```cpp
#include<bits/stdc++.h>
using namespace std;
struct qur
{
	int lowest,all,id,sss;
}qurs[2000001],purs[2000001];
int n,all,qcnt,pcnt,ans[1000001],acnt;
string p;
bool cmp1(qur a,qur b)
{
	return a.lowest>b.lowest;
}
bool cmp2(qur a,qur b)
{
	return a.sss>b.sss;
}
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>p;
		int k=0,low=0;
		for(int j=0;j<p.size();j++)
		{
			if(p[j]=='(') k++;
			else k--;
			low=min(k,low);
		}
		if(low>=0) all+=k,ans[++acnt]=i;
		else
		{
			if(k>=0) qurs[++qcnt].lowest=low,qurs[qcnt].all=k,qurs[qcnt].id=i;
			else purs[++pcnt].lowest=low,purs[pcnt].all=k,purs[pcnt].id=i,purs[pcnt].sss=purs[pcnt].all-purs[pcnt].lowest;
		}
	} 
	sort(qurs+1,qurs+1+qcnt,cmp1);
	sort(purs+1,purs+1+pcnt,cmp2);
	for(int i=1;i<=qcnt;i++)
	{
		if(all+qurs[i].lowest<0)
		{
			cout<<"No"<<endl;
			return 0;
		}
		all+=qurs[i].all; 
		ans[++acnt]=qurs[i].id;
	}
	for(int i=1;i<=pcnt;i++)
	{
		if(all+purs[i].lowest<0)
		{
			cout<<"No"<<endl;
			return 0;
		}
		all+=purs[i].all;
		ans[++acnt]=purs[i].id;
	}
	if(all)
	{
		cout<<"No"<<endl;
		return 0;
	}
	cout<<"Yes"<<endl;
}
```

---

### 题解 7：AT_abc167_f 题解

- 作者：Zhao_daodao（UID 749636）
- 发布时间：2023-05-26 19:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g02awjyu

# [题目传送门](https://www.luogu.com.cn/problem/AT_abc167_f)
# 题目描述
输入一个整数 $n$，以及 $n$ 个字符串。其中只包含 $\texttt{(}$ 和 $\texttt{)}$。问是否可以通过排列组合是组合成的字符串成为一个合法的 **括号序列**。
# 题目分析
对于每一个括号序列，在序列内部化简后一定成为一堆右括号和一堆左括号
左括号，一个右括号。也就是类似 $))))(((($。  

显然剩的左括号的最多,字符串放在最左边。比如 $\texttt{(((}$。


同理，最右边一定是剩的右括号最多的字符串。

先把左括号剩的多的在左边安排好：由于最左边有剩余的左括号，我们每放一个 存在剩右括号的字符串，都会消耗一部分左括号，我们肯定是让消耗少的优先放前面。

### 证明
每次都会补充多余消耗的左括号，所以左括号会一直变大，而每次选择
消耗最少的，显然更优。

### 综上
对于每个字符串 剩下的左括号 $a$，剩下的右括号 $b$。
+ 如果 $a\ge b$，就放到左边。
+ 否则放在右边。
+ 对于左边的字符串，$b$ 越小，越在左边。
+ 对于右边的字符串，$a$ 越小，越在右边。


只需要用用结构体排序，然后看最后方案是否能匹配即可。

# 参考代码
```cpp
#include<bits/stdc++.h>
// #define int long long
using namespace std;
const int MAXN=1e6+5;
int n;
struct node{
    int zuo;
    int you;
}a[MAXN];
int Max(int a,int b){return a>b?a:b;}
bool cmp(node p,node q){
    int pfl=1,qfl=1;//1 右 0 左
    if(p.zuo>=p.you)pfl=0;
    if(q.zuo>=q.you)qfl=0;
    if(pfl!=qfl)
        return pfl<qfl;
    if(!pfl)return p.you<p.you;
    return p.zuo>p.zuo;
}
void check(){
    int zzuo=0,yyou=0;
    for(int i=1;i<=n;i++){
        int t=zzuo;
        zzuo=max(zzuo-a[i].you,int(0));
        yyou+=(a[i].you-(t-zzuo));
        zzuo+=a[i].zuo;
    }
    if(zzuo==yyou&&zzuo==0)
        cout<<"Yes";
    else cout<<"No";
    exit(0);
}
signed main(){
    cin.tie(0);
    cout.tie(0);
    ios::sync_with_stdio(false);
    cin>>n;
    for(int i=1;i<=n;i++){
        string q;
        cin>>q;
        for(int t=0;t<q.size();t++){
            if(q[t]=='(')
                a[i].zuo++;
            else{
                if(a[i].zuo)a[i].zuo--;
                else a[i].you++;
            }
        }
    }
    sort(a+1,a+n+1,cmp);
    check();
}// 已做防抄处理
```

---

### 题解 8：题解 abc167 F -  Bracket Sequencing

- 作者：world_happy（UID 408602）
- 发布时间：2023-10-02 21:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/be8s3zad

# 题解 abc167 F -  Bracket Sequencing

[atcoder 链接](https://atcoder.jp/contests/abc167/tasks/abc167_f)

[luogu 链接](https://www.luogu.com.cn/problem/AT_abc167_f)

## 题意

第一行给出一个 $n$ 表示有 $n$ 个只含有 $\texttt{(,)}$ 的括号序列。（$1\le n\le 10^6$）

之后 $n$ 行，每行一个括号序列。

如果可以通过排列这 $n$ 个括号序列使得其成为一个合法括号序列（即左右括号一一匹配），输出 $\text{Yes}$；如果不能，输出 $\text{No}$。

## 题解

如果我们把 `(` 看成 `1` ，`)` 看成 `-1` 。

则一个括号序列合法的条件就是所有数的和为 $0$ ，且对于任意前 $i$ 个数的和，我们都要其 $> 0$ 。

所以每个字符串我们就只维护它的两个信息：

- 总和
- 最小值（指前缀和中最小的一个）

然后我们就可以进行判断了。

贪心的去考虑。

我们把这些字符串分为总和 $< 0$ 的和总和 $\ge 0$ 的。

对于总和 $\ge 0$ ，如果它的最小值加上我们当前使用字符串的和还大于 $0$ 的话，把它放到这个位置一定是合法的。

所以我们把总和 $\ge 0$ 按照前缀和中的最小值从大到小排序，一次使用，如果不能使用，则一定无解。

证明是显然的。
> 假设遇到了一个字符串 $s$，最小值加总和小于 $0$ ，则对于其他没使用且总和大于 $0$ 的，它们的最小值一定比 $s$ 还小。
>
> 如果选总和小于 $0$ 的，只会让差距越来越大。
>
> **证毕。**

此时我们的就只剩下总和小于 $s$ 的字符串了。

如果我们只用上面的两个信息，是无法正确的贪心的。

反例是好举出的。

考虑如果这个数据是合法的，所以它最后一定会减到 $0$ 。

所以最后一个字符串的最小值一定就是它的总和。

如果最小值小于总和，则一定不合法。

这让我们可以考虑再维护一个信息：总和和最小值的差。

则越靠后的字符串，这个差越小一定不会更劣。

这样子我们就按照这个差从大到小使用字符串，判断是否合法。

时间复杂度：$O(n \log n)$ 。

## code

```cpp
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#include <vector>
#include <cmath>
#include <queue>

using namespace std;

typedef long long ll;
typedef pair<int,int> pii;
const int maxN = 1e6 + 10;
char s[maxN];
vector<pair<int,pii> > b;
vector<pii> a;
int n,m;

int main(){
    scanf("%d",&n);
    int d = 1,dmin = 0;
    for(int i = 1,sn ; i <= n ; ++i){
        scanf("%s",s + 1);
        sn = strlen(s + 1);
        d = 0,dmin = 0;
        for(int j = 1 ; j <= sn ; ++j){
            d += (s[j] == '(') ? 1 : -1;
            dmin = min(d,dmin);
        }
        if(d < 0){
            b.push_back(make_pair(dmin - d,make_pair(dmin,d)));
        }else   a.push_back(make_pair(dmin,d));
    }
    sort(a.begin(),a.end());
    sort(b.begin(),b.end());
    int i = a.size() - 1,j = b.size() - 1;
    d = 0;
    for (; i >= 0 ; --i){
        if(d + a[i].first < 0){
            puts("No");
            return 0;
        }
        d += a[i].second;
    }
    for (j = 0 ; j < b.size() ; ++j){
        if(d + b[j].second.first < 0){
            puts("No");
            return 0;
        }
        d += b[j].second.second;
    }
    if(d == 0)  puts("Yes");
    else        puts("No");
    return 0;
}
```

---

### 题解 9：AT_abc167_f [ABC167F] Bracket Sequencing 题解

- 作者：AbsMatt（UID 739274）
- 发布时间：2023-05-27 22:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4mukdnww

## [题目传送器](https://www.luogu.com.cn/problem/AT_abc167_f)
## [更爽的阅读体验](https://www.luogu.com.cn/blog/yaohaoyou/solution-at-abc167-f)

# 题意
翻译讲的很清楚了，这里不做过多的解释了。

# 思路
### 做法
1. 为了方便后续的操作，我们把输入的 $n$ 个字符串提前进行处理，将可以匹配的括号消除掉，将最后的字符串分段存入 vector。

2. 进行排序：对于每个字符串，令剩下的左括号数为 $a$，剩下的右括号数为 $b$。如果 $a \ge b$，其放到左边。否则，都放在右边。对于左边的字符串，$b$ 越小，越在左边。对于右边的字符串，$a$ 越大，越在左边。

3. 排序后从左往右遍历最后的字符串，进行检查。

### 排序证明
由于最左边有剩余的左括号，我们每放一个 存在剩右括号的字符串，都会消耗一部分左括号，我们肯定是让消耗少的优先放前面。每次都会补充多余消耗的左括号，所以左括号会一直变大，而每次选择消耗最少的，显然更优。

# 总结
时间复杂度为 $O(n \times \log_2n)$，排序时间最长。注意关流同步。
## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn = 1e6 + 10;
int n, ans = 0;
vector<pair<int, int> > v[maxn];  // first 为长度，second 为 0 代表连续 first 个都是 (,second 为 1 代表连续 second 个都是).
string ss[maxn];
struct node
{
    int a, b, id;
} s[maxn];
bool cmp(node x, node y)  // 排序
{
    if (x.a >= x.b)
    {
        if (y.a >= y.b)
            return x.b < y.b;
        return 1;
    }
    else
    {
        if (y.a < y.b)
            return x.a > y.a;
        return 0;
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        // 1. 提前处理
        cin >> ss[i];
        int now = 1, lst0 = -1;
        bool typ = (ss[i][0] == ')');
        for (int j = 1; j < ss[i].length(); j++)
        {
            if (bool(ss[i][j] == ')') == typ)
                now++;
            else
            {
                if (typ)
                    ans += now;
                else
                    ans -= now;
                if (typ)
                {
                    if (lst0 != -1)
                    {
                        int minus = min(v[i][lst0].first, now);
                        v[i][lst0].first -= minus;
                        now -= minus;
                    }
                }
                else
                    lst0 = v[i].size();
                v[i].push_back({now, typ});
                typ = bool(ss[i][j] == ')');
                now = 1;
            }
        }
        if (typ)
            ans += now;
        else
            ans -= now;
        if (typ)
        {
            if (lst0 != -1)
            {
                int minus = min(v[i][lst0].first, now);
                v[i][lst0].first -= minus;
                now -= minus;
            }
        }
        v[i].push_back({now, typ});
    }

    // 2. 求出每个字符串的 a 和 b 并排序
    for (int i = 1; i <= n; i++)
    {
        for (int j = 0; j < v[i].size(); j++)
        {
            if (v[i][j].second)
                s[i].b += v[i][j].first;
            else
                s[i].a += v[i][j].first;
        }
        s[i].id = i;
    }
    sort(s + 1, s + n + 1, cmp);

    // 最后进行检查
    int now = 0;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 0; j < v[s[i].id].size(); j++)
        {
            if (v[s[i].id][j].second)
                now -= v[s[i].id][j].first;
            else
                now += v[s[i].id][j].first;
            if (now < 0)
            {
                cout<<"No";
                exit(0);
            }
        }
    }
    // 输出
    if (now == 0)
        cout<<"Yes";
    else
        cout<<"No";
}
```

---

